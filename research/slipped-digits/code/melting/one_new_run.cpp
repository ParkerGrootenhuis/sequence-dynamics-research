// WAIT_STRUCTURE.md: all waits with v_0 = 3 and exactly one new run among the groups 1 to S, for all slips SFROM..SMAX in one tree.
//   g++ -O3 -march=native -fopenmp -std=c++20;  ./one_new_run SMAX SFROM FILE [THREADS]
// Finished parts are written to FILE.  With the same SMAX, SFROM and FILE the program goes on where it stopped.
//
// Both phases: the digits at 1..S are A 2 1 2 1 .., B 1 2 1 2 ..  The counts c_2..c_{S-1} are free, 1 or 2 in A and mirrored in B.
// c_S is in group S (case I: c_S = v_{S-1}, and group S+1 begins at v_S), or it begins group S+1 (case II: c_S = v_S in A, 3 in B).
// Group S+i has the length c_i of the other text.  What stands in it depends only on c_2..c_i and on S mod 2.  So one tree serves all S.
// The only pruning: c_{S+j} is the length of group 2S+j, and a group of length 3 begins at a count.  Whether group 2S+1 begins at a count is
// not known before S is reached.  So both are kept (mask) until neither is possible in one of the texts.  At S the mask meets the truth.
//
// Printed for each S: leaves = choices that reach S; endless = not broken at about place 1190 - S; crossing = undecided; how many are alive at
// 3S, 3.25S, ..; the last place reached; the longest stretch beyond 2S without a new run in either text; and for both the counts c_1..c_{S-1} of A and the case,
// with the number of new runs beyond S in the two texts.  A choice dies at the first group of length 3 that begins at a digit.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; const int M=1200; int SM,SF;
struct Stat{long leaf=0,end=0,cross=0,h[16]={0};int mx=0,quiet=0;string ms,qs;};
struct T{signed char C[2][M],V[2][M],b[2][100];int s[2],kc[2],kv[2],j[2],par[2],mask[2];}; // slot 2u: c_{S+u}, 2u+1: v_{S+u}
struct Sv{int s[2],kc[2],kv[2],j[2],par[2],mask[2];};
// one group of text x with length L; its digit is V[1-x][next].  0 = contradiction, 1, 2 = new run
static inline int put(T&t,int x,int L){int s=t.s[x],u=s>>1,d,r=1;if(s&1){if(L==3)return 0;d=t.V[x][u];if(L==2){t.C[x][u+1]=d;t.kc[x]=u+1;}}
 else if(L==1){d=6-(u?t.V[x][u-1]:3-t.V[x][0])-t.V[x][u];t.C[x][u]=d;t.kc[x]=u;r=2;}else{d=t.V[x][u];t.C[x][u]=d;t.kc[x]=u;if(L==3){t.C[x][u+1]=d;t.kc[x]=u+1;}}
 t.V[1-x][++t.kv[1-x]]=d;t.s[x]=s+L;return r;}
static inline bool look(T&t){for(int x=0;x<2;x++)while(t.j[x]<t.kc[1-x]){int L=t.C[1-x][++t.j[x]];if(L==3){t.mask[x]&=1<<(t.par[x]^1);if(!t.mask[x])return false;}t.par[x]^=L&1;}return true;}
// mask bit g: "group 2S+1 starts at a slot of kind g" (1 = count).  kind now = g ^ par; needed 1, so g = 1 ^ par
static void leaf(const T&t0,int S,int cs,Stat&z){z.leaf++;static thread_local T t;t=t0;int q[2]={S+S-1+1,S+S-1+1};int lp=2*S,qu=0,dead=0;
 // group 2S has the length c_S of the other text
 int cSA=cs?t.V[0][0]:3-t.V[0][0],cSB=cs?3:3-t.V[1][0];int LS[2]={cSB,cSA};
 for(int x=0;x<2;x++){if(!put(t,x,LS[x])){z.h[0]++;return;}q[x]++;}
 for(int x=0;x<2;x++)if(!(t.mask[x]>>(1-(t.s[x]&1))&1)){z.h[1]++;return;}
 static thread_local vector<pair<int,int>> ln;ln.clear();
 while(!dead){bool mv=false;for(int x=0;x<2&&!dead;x++)while(q[x]<M-S-5){int u=q[x]-2*S;if(u>t.kc[1-x]||(t.s[x]>>1)>t.kv[x])break;int r=put(t,x,t.C[1-x][u]);if(!r){dead=q[x];int y=1-x;while(q[y]<dead){int u=q[y]-2*S;if(u>t.kc[1-y]||(t.s[y]>>1)>t.kv[y])break;int r=put(t,y,t.C[1-y][u]);if(!r){dead=q[y];break;}if(r==2)ln.push_back({q[y],y});q[y]++;}break;}if(r==2)ln.push_back({q[x],x});q[x]++;mv=true;}
  if(!mv&&!dead){if(min(q[0],q[1])>=M-S-5){z.end++;dead=M;}else{z.cross++;dead=min(q[0],q[1]);}}}
 for(int k=2;k<16;k++)if(dead>=S+S*(k+2)/4)z.h[k]++; // alive at S + S*j/4 for j=k+2
 sort(ln.begin(),ln.end());int e=min(dead,min(q[0],q[1])),na=0,nb=0;for(auto&a:ln)if(a.first<e){qu=max(qu,a.first-lp-1);lp=a.first;(a.second?nb:na)++;}qu=max(qu,e-lp-1);
 if(dead>z.mx||qu>z.quiet){string s;for(int i=1;i<S;i++)s+=char('0'+t.b[0][i]);s+=cs?" II":" I";s+=" new "+to_string(na)+","+to_string(nb)+" dead "+to_string(dead)+" quiet "+to_string(qu);if(dead>z.mx){z.mx=dead;z.ms=s;}if(qu>z.quiet){z.quiet=qu;z.qs=s;}}
}
static void rec(T&t,int i,int par,int cs,Stat*z,long&nodes,int stop,vector<T>*out){ // c_2..c_i chosen
 nodes++; if(out&&i==stop){out->push_back(t);return;}
 if(!out||true){int S=i+1;if(S>=SF&&S<=SM&&(S&1)==par&&z)leaf(t,S,cs,z[S]);} if(i+1>=SM)return;
 Sv o;memcpy(&o,t.s,sizeof o);
 for(int a=1;a<=2;a++){t.b[0][i+1]=a;t.b[1][i+1]=3-a;if(put(t,0,3-a)&&put(t,1,a)&&look(t))rec(t,i+1,par,cs,z,nodes,stop,out);memcpy(t.s,&o,sizeof o);}}
int main(int c,char**w){SM=atoi(w[1]);SF=atoi(w[2]);if(c>4)omp_set_num_threads(atoi(w[4]));int P=min(18,SF-2);double t0=omp_get_wtime();
 vector<pair<T,int>> job;for(int k=0;k<4;k++){int par=k&1,cs=k>>1;T t;memset(&t,0,sizeof t);t.V[0][0]=par?2:1;t.V[1][0]=3-t.V[0][0];t.b[0][1]=1;t.b[1][1]=2;t.s[0]=t.s[1]=cs?0:1;t.kc[0]=t.kc[1]=cs?-1:0;t.mask[0]=t.mask[1]=3;
  if(cs)t.kc[0]=t.kc[1]=0; if(!put(t,0,2)||!put(t,1,1)||!look(t))continue;vector<T> v;long n=0;rec(t,1,par,cs,nullptr,n,P,&v);for(auto&e:v)job.push_back({e,k});}
 set<int> done;map<int,Stat> tot;auto add=[&](int S,const Stat&a){Stat&z=tot[S];z.leaf+=a.leaf;z.end+=a.end;z.cross+=a.cross;for(int k=0;k<16;k++)z.h[k]+=a.h[k];if(a.mx>z.mx||(a.mx==z.mx&&a.ms<z.ms)){z.mx=a.mx;z.ms=a.ms;}if(a.quiet>z.quiet||(a.quiet==z.quiet&&a.qs<z.qs)){z.quiet=a.quiet;z.qs=a.qs;}};
 const int G=64;int parts=(job.size()+G-1)/G;string of=w[3];{ifstream f(of);string l;map<int,vector<pair<int,Stat>>> tmp;while(getline(f,l)){istringstream s(l);string k;s>>k;if(k=="P"){int p;s>>p;done.insert(p);for(auto&e:tmp[p])add(e.first,e.second);}else if(k=="S"){int p,S;Stat a;s>>p>>S>>a.leaf>>a.end>>a.cross;for(auto&h:a.h)s>>h;s>>a.mx>>a.quiet;getline(s,k,'|');getline(s,a.ms,'|');getline(s,a.qs,'|');tmp[p].push_back({S,a});}}}
 ofstream f(of,ios::app);long nodes=0;fprintf(stderr,"%zu jobs, %d parts, %zu done before\n",job.size(),parts,done.size());
 #pragma omp parallel for schedule(dynamic,1) reduction(+:nodes)
 for(int p=0;p<parts;p++){if(done.count(p))continue;vector<Stat> z(SM+1);for(size_t q=p;q<job.size();q+=parts){T t=job[q].first;rec(t,P,job[q].second&1,job[q].second>>1,z.data(),nodes,-1,nullptr);}
  #pragma omp critical
  {for(int S=SF;S<=SM;S++){Stat&a=z[S];f<<"S "<<p<<" "<<S<<" "<<a.leaf<<" "<<a.end<<" "<<a.cross;for(auto h:a.h)f<<" "<<h;f<<" "<<a.mx<<" "<<a.quiet<<" |"<<a.ms<<"|"<<a.qs<<"|\n";add(S,a);}f<<"P "<<p<<endl;}}
 fprintf(stderr,"nodes %ld, %.1f s\n",nodes,omp_get_wtime()-t0);
 for(auto&e:tot){auto&a=e.second;int S=e.first;printf("S=%d leaves %ld endless %ld crossing %ld; alive at 3S, 3.25S, ..:",S,a.leaf,a.end,a.cross);for(int k=6;k<12;k++)printf(" %ld",a.h[k]);
  printf("; last %d, quiet %d\n  longest %s\n  quietest %s\n",a.mx,a.quiet,a.ms.c_str(),a.qs.c_str());}}
