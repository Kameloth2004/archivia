#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <complex>
#include <stdexcept>
#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdint>
#include <string>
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


 // Experimental batch: accumulate harmonics in the same order as wave().
 // Horizontal interpolation is independent of the output row.
py::array_t<double> wave_batch(Array<C> nodes, Array<int64_t> iy, Array<int64_t> ix,
                              Array<double> wy, Array<double> wx, Array<C> phases) {
    if(nodes.ndim()!=3 || nodes.shape(1)!=3 || nodes.shape(2)!=3 ||
       iy.ndim()!=1 || ix.ndim()!=1 || wy.ndim()!=1 || wx.ndim()!=1 || phases.ndim()!=2 ||
       iy.size()!=wy.size() || ix.size()!=wx.size() ||
       phases.shape(0)!=nodes.shape(0) || phases.shape(1)!=iy.size() ||
       nodes.shape(0)>256 || iy.size()>4096 || ix.size()>4096)
        throw std::invalid_argument("Invalid wave batch shapes");
    auto n=nodes.unchecked<3>(); auto y=iy.unchecked<1>(); auto x=ix.unchecked<1>();
    auto a=wy.unchecked<1>(); auto b=wx.unchecked<1>(); auto p=phases.unchecked<2>();
    const auto h=iy.size(), w=ix.size(), count=nodes.shape(0);
    for(py::ssize_t i=0;i<h;++i)
        if(y(i)<0 || y(i)>1 || !std::isfinite(a(i)) || a(i)<0 || a(i)>1)
            throw std::invalid_argument("Invalid vertical weights");
    for(py::ssize_t j=0;j<w;++j)
        if(x(j)<0 || x(j)>1 || !std::isfinite(b(j)) || b(j)<0 || b(j)>1)
            throw std::invalid_argument("Invalid horizontal weights");
    py::array_t<double> result({h,w});
    auto out=result.mutable_unchecked<2>();
    {
        py::gil_scoped_release release;
        std::vector<C> horizontal(static_cast<size_t>(3*w));
        for(py::ssize_t i=0;i<h;++i)
            for(py::ssize_t j=0;j<w;++j) out(i,j)=0.;
        for(py::ssize_t k=0;k<count;++k) {
            for(py::ssize_t row=0;row<3;++row)
                for(py::ssize_t j=0;j<w;++j)
                    horizontal[row*w+j]=n(k,row,x(j))*(1-b(j))+n(k,row,x(j)+1)*b(j);
            for(py::ssize_t i=0;i<h;++i)
                for(py::ssize_t j=0;j<w;++j) {
                    const C upper=horizontal[y(i)*w+j];
                    const C lower=horizontal[(y(i)+1)*w+j];
                    out(i,j)+=((upper*(1-a(i))+lower*a(i))*p(k,i)).real();
                }
        }
    }
    return result;
}

// Pairwise float32 reduction retaining original column positions (masked
// samples contribute zero). Eight accumulators and 128-element blocks
// approximate NumPy's contiguous float32 reduction order.
static float pairwise_sum(const float* p, size_t n) {
    if(n<8) {
        float s=-0.f;
        for(size_t i=0;i<n;++i) s+=p[i];
        return s;
    }
    if(n<=128) {
        float r[8]={p[0],p[1],p[2],p[3],p[4],p[5],p[6],p[7]};
        size_t i=8;
        for(;i+7<n;i+=8)
            for(size_t j=0;j<8;++j) r[j]+=p[i+j];
        float s=((r[0]+r[1])+(r[2]+r[3]))+((r[4]+r[5])+(r[6]+r[7]));
        for(;i<n;++i) s+=p[i];
        return s;
    }
    size_t split=n/2;
    split-=split%8;
    return pairwise_sum(p,split)+pairwise_sum(p+split,n-split);
}

// Experimental profile extraction: only the reduction strategy changes.
py::object extract_profiles(Array<uint8_t> block, Array<bool> excluded,
                            const std::string& accumulation) {
    if(accumulation!="sequential" && accumulation!="pairwise" && accumulation!="float64")
        throw std::invalid_argument("Invalid accumulation strategy");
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
        std::vector<float> clipped(static_cast<size_t>(w));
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
                float mean;
                if(accumulation=="float64") {
                    double sum=0.;
                    for(auto x:pairs) sum+=static_cast<double>(std::clamp(values[x],low,high));
                    mean=static_cast<float>(sum/static_cast<double>(n));
                } else if(accumulation=="pairwise") {
                    std::fill(clipped.begin(),clipped.end(),0.f);
                    for(auto x:pairs) clipped[x]=std::clamp(values[x],low,high);
                    mean=pairwise_sum(clipped.data(),clipped.size())/static_cast<float>(n);
                } else {
                    float sum=0.f;
                    for(auto x:pairs) sum+=std::clamp(values[x],low,high);
                    mean=sum/static_cast<float>(n);
                }
                out(c,y)=static_cast<double>(mean);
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

// At most four neighboring cells per node, in NumPy's logical row order.
py::array_t<C> coefficient_nodes(Array<C> values, Array<bool> active) {
    if(values.ndim()!=2 || active.ndim()!=2 ||
       values.shape(0)!=active.shape(0) || values.shape(1)!=active.shape(1) ||
       values.shape(0)<1 || values.shape(1)<1)
        throw std::invalid_argument("Invalid coefficient grid");
    const auto rows=values.shape(0), cols=values.shape(1);
    // Restoration grids are small; bound the experimental API as well.
    if(rows>1024 || cols>1024)
        throw std::invalid_argument("Coefficient grid too large");
    py::array_t<C> result({2*rows+1,2*cols+1});
    auto v=values.unchecked<2>();
    auto a=active.unchecked<2>();
    auto out=result.mutable_unchecked<2>();
    {
        py::gil_scoped_release release;
        for(py::ssize_t y=0;y<2*rows+1;++y) {
            const auto y0=y==0 ? 0 : (y-1)/2;
            const auto y1=std::min(rows,y/2+1);
            for(py::ssize_t x=0;x<2*cols+1;++x) {
                const auto x0=x==0 ? 0 : (x-1)/2;
                const auto x1=std::min(cols,x/2+1);
                bool allowed=true;
                for(auto i=y0;i<y1;++i)
                    for(auto j=x0;j<x1;++j)
                        allowed=allowed && a(i,j);
                out(y,x)=C(0.,0.);
                if(!allowed) continue;
                // Match the NumPy complex128 pairwise reduction order.
                // Neighborhoods contain exactly 1, 2 or 4 cells.
                C terms[4];
                size_t n=0;
                for(auto i=y0;i<y1;++i)
                    for(auto j=x0;j<x1;++j)
                        terms[n++]=v(i,j);
                if(n==1) out(y,x)=terms[0];
                else if(n==2) out(y,x)=(terms[0]+terms[1])*0.5;
                else out(y,x)=((terms[0]+terms[1])+(terms[2]+terms[3]))*0.25;
            }
        }
    }
    return result;
}

PYBIND11_MODULE(_archivia_native,m) {
    m.attr("wave_batch_api_version")=1;
    m.def("wave_batch",&wave_batch,py::arg("nodes").noconvert(),py::arg("iy").noconvert(),
          py::arg("ix").noconvert(),py::arg("wy").noconvert(),py::arg("wx").noconvert(),
          py::arg("phases").noconvert());
    m.attr("coefficient_nodes_api_version")=1;
    m.def("coefficient_nodes",&coefficient_nodes,py::arg("values").noconvert(),py::arg("active").noconvert());
    m.attr("api_version")=1;
    m.attr("profiles_api_version")=2;
    m.def("extract_profiles",&extract_profiles,py::arg("block").noconvert(),
          py::arg("excluded").noconvert(),py::arg("accumulation")="sequential");
    m.def("wave",&wave,py::arg("nodes").noconvert(),py::arg("iy").noconvert(),
          py::arg("ix").noconvert(),py::arg("wy").noconvert(),py::arg("wx").noconvert(),
          py::arg("phase").noconvert());
}
