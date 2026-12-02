#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <vector>
#include <chrono>
#include <stdexcept>
#ifdef __CUDACC__
#include <cuda_runtime.h>
#define HD __host__ __device__
#define CHECK(x) do { auto e=(x); if(e!=cudaSuccess) throw std::runtime_error(cudaGetErrorString(e)); } while(0)
#else
#define HD
#endif
using U=uint64_t;
constexpr int MAXR=392;
struct Pair {U a,b;};
HD U closure(const Pair* rx,const U* cats,const unsigned char* active,int r,U food,bool strict){
 U seen=food,old;
 do {old=seen;for(int i=0;i<r;i++)if(active[i]&&(rx[i].a&seen)==rx[i].a&&(!strict||(cats[i]&seen)))seen|=rx[i].b;}while(seen!=old);
 return seen;
}
HD Pair solve(const Pair* rx,const U* cats,int r,U food){
 unsigned char active[MAXR];for(int i=0;i<r;i++)active[i]=1;
 bool changed;do {changed=false;U seen=closure(rx,cats,active,r,food,false);for(int i=0;i<r;i++)if(active[i]&&((rx[i].a&seen)!=rx[i].a||!(cats[i]&seen))){active[i]=0;changed=true;}}while(changed);
 Pair z{0,0};for(int i=0;i<r;i++){z.a+=active[i];active[i]=1;}
 U seen=closure(rx,cats,active,r,food,true);for(int i=0;i<r;i++)z.b+=((rx[i].a&seen)==rx[i].a&&bool(cats[i]&seen));return z;
}
#ifdef __CUDACC__
__global__ void kernel(const Pair* rx,const U* cats,Pair* out,int r,int n,U food){int i=blockIdx.x*blockDim.x+threadIdx.x;if(i<n)out[i]=solve(rx,cats+size_t(i)*r,r,food);}
#endif
void read(std::ifstream& f,void* p,size_t n){if(!f.read((char*)p,n))throw std::runtime_error("truncated input");}
int main(int argc,char** argv){try{
 if(argc<2)throw std::runtime_error("usage: compare <input.bin> [more.bin ...]");
 for(int a=1;a<argc;a++){
 std::ifstream f(argv[a],std::ios::binary);U h[3];read(f,h,sizeof h);if(!h[0]||h[0]>MAXR||!h[1]||h[1]>1000000)throw std::runtime_error("invalid dimensions");int r=h[0],n=h[1];U food=h[2];
 std::vector<Pair> rx(r),expected(n),cpu(n),gpu(n);std::vector<U> cats(size_t(r)*n);read(f,rx.data(),r*sizeof(Pair));for(int i=0;i<n;i++){read(f,cats.data()+size_t(i)*r,r*sizeof(U));read(f,&expected[i],sizeof(Pair));}
 auto t=std::chrono::steady_clock::now();for(int i=0;i<n;i++)cpu[i]=solve(rx.data(),cats.data()+size_t(i)*r,r,food);double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();for(int i=0;i<n;i++)if(cpu[i].a!=expected[i].a||cpu[i].b!=expected[i].b)throw std::runtime_error("CPU mismatch");
 printf("%s: %d Python/C++ agreements; CPU seconds %.6f",argv[a],n,sec);
#ifdef __CUDACC__
 Pair *dr,*dout;U* dc;CHECK(cudaMalloc(&dr,r*sizeof(Pair)));CHECK(cudaMalloc(&dc,cats.size()*sizeof(U)));CHECK(cudaMalloc(&dout,n*sizeof(Pair)));CHECK(cudaDeviceSynchronize());t=std::chrono::steady_clock::now();CHECK(cudaMemcpy(dr,rx.data(),r*sizeof(Pair),cudaMemcpyHostToDevice));CHECK(cudaMemcpy(dc,cats.data(),cats.size()*sizeof(U),cudaMemcpyHostToDevice));kernel<<<(n+127)/128,128>>>(dr,dc,dout,r,n,food);CHECK(cudaGetLastError());CHECK(cudaMemcpy(gpu.data(),dout,n*sizeof(Pair),cudaMemcpyDeviceToHost));double g=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();for(int i=0;i<n;i++)if(gpu[i].a!=expected[i].a||gpu[i].b!=expected[i].b)throw std::runtime_error("GPU mismatch");printf("; GPU verified; transfer+kernel seconds %.6f; ratio %.3f",g,sec/g);CHECK(cudaFree(dr));CHECK(cudaFree(dc));CHECK(cudaFree(dout));
#endif
 puts("");}
 return 0;}catch(const std::exception& e){fprintf(stderr,"%s\n",e.what());return 1;}}
