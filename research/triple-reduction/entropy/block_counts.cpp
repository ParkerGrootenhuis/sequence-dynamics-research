// Count every block of widths 1..15 that appears by step 20000.
// A width-k window is either a prefix of a (k+1)-window or a row suffix.
#include <vector>
#include <cstdio>
using namespace std;
int main(){
 const int K=15;
 vector<vector<unsigned char>> seen(K+1);
 int pow3[K+1]={1};
 for(int k=1;k<=K;k++){
    pow3[k]=3*pow3[k-1];
    seen[k].resize(2*pow3[k]);
 }
 vector<int> row{1},next;
 for(int n=0;n<=20000;n++){
    int d=2-(row.size()%2);
    next.clear();
    if(row[0]==3-d)next.push_back(1);
    int w=0;
    for(int j=0;j<(int)row.size();j++,d=3-d){
        w=(3*w+row[j]-1)%pow3[K];
        if(j>=K-1)seen[K][w+(d-1)*pow3[K]]=1; // K odd
        next.push_back(1+(row[j]==d)+(j+1<row.size() && row[j+1]==d));
    }
    for(int k=1;k<K && k<=row.size();k++)
        seen[k][w%pow3[k]+(k%2==0)*pow3[k]]=1;
    row.swap(next);
 }
 for(int k=K;k>0;k--){
    int count=0;
    for(int j=0;j<2*pow3[k];j++)if(seen[k][j]){
        count++; if(k>1) seen[k-1][j/3]=1;
    }
    printf("%d %d\n",k,count);
 }
}
