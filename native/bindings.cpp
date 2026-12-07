#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <complex>
#include <stdexcept>
#include <cmath>
namespace py = pybind11;
using C = std::complex<double>;
template<class T> using Array = py::array_t<T, py::array::c_style>;
py::array_t<double> wave(Array<C> nodes, Array<int64_t> iy, Array<int64_t> ix,
                        Array<double> wy, Array<double> wx, Array<C> phase) {
    if(nodes.ndim()!=2 || nodes.shape(0)!=3 || nodes.shape(1)!=3 ||
       iy.ndim()!=1 || ix.ndim()!=1 || wy.ndim()!=1 || wx.ndim()!=1 || phase.ndim()!=1 ||
       iy.size()!=wy.size() || ix.size()!=wx.size() || iy.size()!=phase.size())
        throw std::invalid_argument("Invalid wave shapes");
    auto n=nodes.unchecked<2>(); auto y=iy.unchecked<1>(); auto x=ix.unchecked<1>();
    auto a=wy.unchecked<1>(); auto b=wx.unchecked<1>(); auto p=phase.unchecked<1>();
    for(py::ssize_t i=0;i<iy.size();++i)
        if(y(i)<0 || y(i)>1 || !std::isfinite(a(i)) || a(i)<0 || a(i)>1)
            throw std::invalid_argument("Invalid vertical weights");
    for(py::ssize_t j=0;j<ix.size();++j)
        if(x(j)<0 || x(j)>1 || !std::isfinite(b(j)) || b(j)<0 || b(j)>1)
            throw std::invalid_argument("Invalid horizontal weights");
    py::array_t<double> result({iy.size(),ix.size()});
    auto out=result.mutable_unchecked<2>();
    {
        py::gil_scoped_release release;
        for(py::ssize_t i=0;i<iy.size();++i)
            for(py::ssize_t j=0;j<ix.size();++j) {
                C upper=n(y(i),x(j))*(1-b(j))+n(y(i),x(j)+1)*b(j);
                C lower=n(y(i)+1,x(j))*(1-b(j))+n(y(i)+1,x(j)+1)*b(j);
                out(i,j)=((upper*(1-a(i))+lower*a(i))*p(i)).real();
            }
    }
    return result;
}
PYBIND11_MODULE(_archivia_native,m) {
    m.attr("api_version")=1;
    m.def("wave",&wave,py::arg("nodes").noconvert(),py::arg("iy").noconvert(),
          py::arg("ix").noconvert(),py::arg("wy").noconvert(),py::arg("wx").noconvert(),
          py::arg("phase").noconvert());
}
