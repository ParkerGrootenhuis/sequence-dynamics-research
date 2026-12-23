// All complex roots of a monic squarefree integer polynomial H, with a rigorous count of the roots
// outside the unit circle.
//   ./roots < input        input: "n", then n+1 integer coefficients, leading first
// 1. Approximation (no rigour needed): Ehrlich-Aberth iteration in GMP floats, started from the
//    Newton polygon of |coefficients|.
// 2. Certification (exact integers): each approximation z is rounded to a dyadic number. H(z) and
//    H'(z) are computed in fixed point with an explicit rounding bound. For any z with H'(z) != 0,
//    H has a root within n|H(z)/H'(z)| of z. If the n discs so obtained are pairwise disjoint, each
//    holds exactly one root. A disc clear of the unit circle settles its root's side.
// Written for this repository.
#include <iostream>
#include <vector>
#include <complex>
#include <cmath>
#include <algorithm>
#include <gmpxx.h>
#include <omp.h>
using namespace std;
typedef complex<double> C;
struct Z{mpf_class r,i;};
static int n; static vector<mpz_class> a; static vector<mpf_class> f;
static double lg(const mpz_class&v){long e;double d=mpz_get_d_2exp(&e,v.get_mpz_t());return d==0?-INFINITY:log2(fabs(d))+e;}
static double lgf(const mpf_class&v){long e;double d=mpf_get_d_2exp(&e,v.get_mpf_t());return d==0?-INFINITY:log2(fabs(d))+e;}
int main(int argc,char**argv){
  int prec=argc>1?atoi(argv[1]):384; mpf_set_default_prec(prec);
  cin>>n; a.resize(n+1); for(auto&v:a)cin>>v; f.resize(n+1); for(int i=0;i<=n;i++)f[i]=mpf_class(a[i],prec);
  // initial guesses: upper convex hull of (k, log2|coef of x^k|)
  vector<double> L(n+1); for(int k=0;k<=n;k++)L[k]=lg(a[n-k]);
  vector<int> h; for(int k=0;k<=n;k++){ if(isinf(L[k]))continue; while(h.size()>1){int p=h[h.size()-2],q=h.back(); if((L[q]-L[p])*(k-p)<=(L[k]-L[p])*(q-p))h.pop_back(); else break;} h.push_back(k);}
  vector<Z> z(n); int c=0;
  for(size_t s=0;s+1<h.size();s++){int p=h[s],q=h[s+1];double r=exp2((L[p]-L[q])/(q-p));for(int j=0;j<q-p;j++){double th=2*M_PI*j/(q-p)+0.7+0.37*s;z[c].r=mpf_class(r*cos(th),prec);z[c].i=mpf_class(r*sin(th),prec);c++;}}
  vector<char> done(n,0); vector<C> zd(n); int it=0,left=n;
  for(;it<400&&left;it++){
    for(int i=0;i<n;i++)zd[i]=C(z[i].r.get_d(),z[i].i.get_d());
    vector<Z> nz=z; vector<char> nd=done;
    #pragma omp parallel
    { mpf_class br(0,prec),bi(0,prec),dr(0,prec),di(0,prec),t(0,prec),u(0,prec),v(0,prec),w(0,prec);
    #pragma omp for schedule(dynamic,8)
    for(int i=0;i<n;i++){ if(done[i])continue;
      const mpf_class&x=z[i].r,&y=z[i].i; br=f[0];bi=0;dr=0;di=0;
      for(int k=1;k<=n;k++){
        t=dr*x;u=di*y;v=dr*y;w=di*x;dr=t-u;dr+=br;di=v+w;di+=bi;
        t=br*x;u=bi*y;v=br*y;w=bi*x;br=t-u;if(a[k]!=0)br+=f[k];bi=v+w;}
      // N = H/H'
      t=dr*dr;u=di*di;t+=u; if(t==0){nz[i].r+=1e-3;continue;}
      u=br*dr;v=bi*di;u+=v;u/=t; v=bi*dr;w=br*di;v-=w;v/=t;
      C s=0; for(int j=0;j<n;j++)if(j!=i){ C d=zd[i]-zd[j]; double q=norm(d);
          if(q<1e-18){ mpf_class e1(z[i].r-z[j].r),e2(z[i].i-z[j].i); d=C(e1.get_d(),e2.get_d()); q=norm(d); if(q==0){d=C(1e-12,1e-12*(i-j));q=norm(d);} }
          s+=conj(d)/q; }
      C N(u.get_d(),v.get_d()); C den=C(1)-N*s; C k=C(1)/den;   // correction N*k
      mpf_class kr(k.real(),prec),ki(k.imag(),prec);
      t=u*kr;w=v*ki;t-=w; mpf_class o(u*ki+v*kr,prec);
      nz[i].r-=t;nz[i].i-=o;
      double m=max(lgf(t),lgf(o)); if(m<-110)nd[i]=1; }
    }
    z=nz;done=nd;left=count(done.begin(),done.end(),0);
    if(it%10==0)cerr<<"iteration "<<it<<" remaining "<<left<<endl;
  }
  cerr<<"iterations "<<it<<" unconverged "<<left<<endl;
  // certification
  const int Q=160; vector<mpz_class> X(n),Y(n); vector<double> rad(n); bool ok=true; double maxr=0;
  #pragma omp parallel for schedule(dynamic,8)
  for(int i=0;i<n;i++){
    mpf_class s(0,prec); mpf_mul_2exp(s.get_mpf_t(),z[i].r.get_mpf_t(),Q); X[i]=mpz_class(s); mpf_mul_2exp(s.get_mpf_t(),z[i].i.get_mpf_t(),Q); Y[i]=mpz_class(s);
    // |z| <= M = 1 + e; work with W fractional bits
    double az=hypot(X[i].get_d(),Y[i].get_d())/pow(2,Q); double lm=n*log2(max(1.0,az)*(1+1e-12));
    int W=512; mpz_class br=a[0],bi=0,dr=0,di=0,t,u; br<<=W;
    for(int k=1;k<=n;k++){
      t=dr*X[i]-di*Y[i];u=dr*Y[i]+di*X[i];t>>=Q;u>>=Q;dr=t+br;di=u+bi;
      t=br*X[i]-bi*Y[i];u=br*Y[i]+bi*X[i];t>>=Q;u>>=Q;br=t+(a[k]<<W);bi=u; }
    // rounding: every floor is off by < 1 unit, i.e. < 2 units as a complex number, so with m=max(1,|z|)
    // |error of H| < 2 n m^n units and |error of H'| < 2 n m^n + n*(2 n m^n) <= 4 n^2 m^n units
    auto mag=[&](const mpz_class&p,const mpz_class&q){return 0.5*0+max(lg(p),lg(q));}; // log2 of max norm
    double eB=log2(2.0*n)+lm+1, eD=log2(4.0*n*(double)n)+lm+1;
    double up=max(mag(br,bi)+0.51,eB)+1;              // log2 upper bound for |H(z)| (units)
    double lo=mag(dr,di)-0.01;                        // log2 lower bound for computed |H'(z)|
    if(!(lo>eD+2)){rad[i]=INFINITY;continue;}
    lo-=1; rad[i]=exp2(log2((double)n)+up-lo+0.01);
  }
  for(double r:rad){maxr=max(maxr,r);}
  if(!(maxr<1e-9))ok=false;
  // disjointness: sort by real part, compare neighbours within 2*maxr (exact integers scaled by 2^Q)
  vector<int> id(n);for(int i=0;i<n;i++)id[i]=i; sort(id.begin(),id.end(),[&](int p,int q){return X[p]<X[q];});
  double mind=INFINITY;
  if(ok){ double win=max(2.5*maxr,1e-7);
    for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){mpz_class dx=X[id[q]]-X[id[p]];double d=dx.get_d()/pow(2,Q);if(d>win)break;mpz_class dy=Y[id[q]]-Y[id[p]];double e=dy.get_d()/pow(2,Q);double D=hypot(d,e);mind=min(mind,D);if(!(D*(1-1e-9)>rad[id[p]]+rad[id[q]]))ok=false;} }
  int out=0,in=0,und=0; double big=0,second=0,near1=INFINITY; int bi=-1,realroots=0,realout=0; mpz_class one=1; one<<=2*Q;
  for(int i=0;i<n;i++){ mpz_class g=X[i]*X[i]+Y[i]*Y[i]-one; double d=g.get_d()/pow(2,Q)/pow(2,Q); // |z|^2-1
    double m=sqrt(1+d); double gap=fabs(d)/(m+1); near1=min(near1,gap);
    if(!(gap*(1-1e-9)>rad[i]))und++; else if(d>0)out++; else in++;
    double ay=fabs(Y[i].get_d())/pow(2,Q); if(ay<=rad[i]){realroots++; if(d>0)realout++;}
    if(m>big){second=big;big=m;bi=i;} else second=max(second,m); }
  printf("degree %d certified %s outside %d inside %d undecided %d real %d real_outside %d rho %.12f second_modulus %.12f max_radius %.2e min_gap_to_circle %.2e\n",n,ok&&!und?"yes":"NO",out,in,und,realroots,realout,X[bi].get_d()/pow(2,Q),second,maxr,near1);
  if(argc>2){FILE*g=fopen(argv[2],"w");for(int i=0;i<n;i++)fprintf(g,"%.17g %.17g\n",X[i].get_d()/pow(2,Q),Y[i].get_d()/pow(2,Q));fclose(g);}
  return ok&&!und?0:1;
}
