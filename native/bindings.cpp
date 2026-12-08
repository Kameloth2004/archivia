#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <complex>
#include <stdexcept>
#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdint>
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

// Experimental profile extraction. Keep float32 channel arithmetic; use
// float32 robust means and double interpolation, as in the NumPy reference.
py::object extract_profiles(Array<uint8_t> block, Array<bool> excluded) {
    if(block.ndim()!=2 && block.ndim()!=3)
        throw std::invalid_argument("Expected grayscale, RGB or RGBA");
    const auto h=block.shape(0), w=block.shape(1);
    const auto channels=block.ndim()==2 ? 1 : block.shape(2);
    if(h<2 || w<1 || (block.ndim()==3 && channels!=3 && channels!=4) ||
       excluded.ndim()!=2 || excluded.shape(0)!=h || excluded.shape(1)!=w)
        throw std::invalid_argument("Invalid profile shape");
    const auto* src=block.data();
    const auto* mask=excluded.data();
    const int count=channels==1 ? 1 : 3;
    py::array_t<double> result({static_cast<py::ssize_t>(count),h-1});
    auto out=result.mutable_unchecked<2>();
    bool supported=false;
    {
        py::gil_scoped_release release;
        std::vector<unsigned char> valid(static_cast<size_t>(h*w));
        std::vector<py::ssize_t> rows;
        std::vector<float> values(static_cast<size_t>(w));
        std::vector<float> sorted;
        sorted.reserve(static_cast<size_t>(w));
        std::vector<py::ssize_t> pairs;
        pairs.reserve(static_cast<size_t>(w));
        auto channel=[&](py::ssize_t index,int c)->float {
            const auto* p=src+index*channels;
            if(channels==1) return static_cast<float>(p[0]);
            const float r=p[0],g=p[1],b=p[2];
            if(c==1) return r-g;
            if(c==2) return b-g;
            const float yr=.2126f*r, yg=.7152f*g, yb=.0722f*b;
            return (yr+yg)+yb;
        };
        for(py::ssize_t i=0;i<h*w;++i)
            valid[i]=!mask[i] && (channels!=4 || src[i*channels+3]>0);
        const auto minimum=std::max<py::ssize_t>(4,(w+1)/2);
        for(py::ssize_t y=0;y<h-1;++y) {
            pairs.clear();
            for(py::ssize_t x=0;x<w;++x) {
                const auto i=y*w+x;
                if(valid[i] && valid[i+w]) pairs.push_back(x);
            }
            if(static_cast<py::ssize_t>(pairs.size())<minimum) continue;
            rows.push_back(y);
            for(int c=0;c<count;++c) {
                sorted.clear();
                for(auto x:pairs) {
                    const auto i=y*w+x;
                    const float d=channel(i+w,c)-channel(i,c);
                    values[x]=d;
                    sorted.push_back(d);
                }
                const auto n=sorted.size(), mid=n/2;
                std::nth_element(sorted.begin(),sorted.begin()+mid,sorted.end());
                float center=sorted[mid];
                if(n%2==0)
                    center=(*std::max_element(sorted.begin(),sorted.begin()+mid)+center)*.5f;
                const float low=center-2.f, high=center+2.f;
                // Accumulate in original column order. Float32 reduction
                // may differ slightly from NumPy's pairwise summation.
                float sum=0.f;
                for(auto x:pairs) sum+=std::clamp(values[x],low,high);
                out(c,y)=static_cast<double>(sum/static_cast<float>(n));
            }
        }
        supported=static_cast<double>(rows.size())/static_cast<double>(h-1)>=.95;
        if(supported) {
            for(int c=0;c<count;++c) {
                auto first=rows.front(), last=rows.back();
                for(py::ssize_t y=0;y<first;++y) out(c,y)=out(c,first);
                for(py::ssize_t y=last+1;y<h-1;++y) out(c,y)=out(c,last);
                for(size_t k=1;k<rows.size();++k) {
                    auto left=rows[k-1],right=rows[k];
                    if(right-left<=1) continue;
                    double slope=(out(c,right)-out(c,left))/static_cast<double>(right-left);
                    for(auto y=left+1;y<right;++y) out(c,y)=out(c,left)+slope*(y-left);
                }
            }
        }
    }
    if(!supported) return py::none();
    return result;
}

PYBIND11_MODULE(_archivia_native,m) {
    m.attr("api_version")=1;
    m.attr("profiles_api_version")=1;
    m.def("extract_profiles",&extract_profiles,py::arg("block").noconvert(),py::arg("excluded").noconvert());
    m.def("wave",&wave,py::arg("nodes").noconvert(),py::arg("iy").noconvert(),
          py::arg("ix").noconvert(),py::arg("wy").noconvert(),py::arg("wx").noconvert(),
          py::arg("phase").noconvert());
}
