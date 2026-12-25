/* rasterizador ortografico visto desde +Z: triangulos con normal por vertice -> altura y normal */
#include <math.h>
#include <stdlib.h>
void ras(const float*t,int n,int W,int H,float cx,float cy,float s,float*z,float*nm){for(int i=0;i<n;i++){const float*q=t+i*18;float X[3],Y[3];for(int k=0;k<3;k++){X[k]=(q[k*6]-cx)*s+W*.5f;Y[k]=H*.5f-(q[k*6+1]-cy)*s;}
 float d=(X[1]-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(Y[1]-Y[0]);if(fabsf(d)<1e-6f)continue;int x0=fmaxf(0,floorf(fminf(X[0],fminf(X[1],X[2])))),x1=fminf(W-1,ceilf(fmaxf(X[0],fmaxf(X[1],X[2])))),y0=fmaxf(0,floorf(fminf(Y[0],fminf(Y[1],Y[2])))),y1=fminf(H-1,ceilf(fmaxf(Y[0],fmaxf(Y[1],Y[2]))));
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f,b=((px-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(py-Y[0]))/d,c=((X[1]-X[0])*(py-Y[0])-(px-X[0])*(Y[1]-Y[0]))/d,a=1-b-c;if(a<-1e-4f||b<-1e-4f||c<-1e-4f)continue;float h=a*q[2]+b*q[8]+c*q[14];int j=y*W+x;if(h>z[j]){z[j]=h;for(int k=0;k<3;k++)nm[j*3+k]=a*q[3+k]+b*q[9+k]+c*q[15+k];}}}}
