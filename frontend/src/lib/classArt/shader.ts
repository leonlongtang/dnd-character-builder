/** Draws a class painting with moving paint, flames, lights and the signature move. Driven by scenes.ts. */
export const VERTEX = "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";

export const FRAGMENT = `
// T: the painting. G2: the painting without the character. crop: where it sits on the canvas. par: parallax.
// A,B: flow zones. G,C: lights. L,M,N,Q: living fire and magic. All positions are 0-1 across the painting.
precision highp float;
uniform sampler2D T;
uniform vec2 res,par,at;
uniform vec4 crop,fig,A[8],B[8],G[8];
uniform vec4 C[8],L[6],M[6],N[6];
uniform vec3 flashC;
uniform vec2 beam;
uniform float t,surge,flash,veil,Q[6];
uniform sampler2D G2;
// value noise
float h(vec2 p){
  p=fract(p*vec2(123.34,456.21));
  p+=dot(p,p+45.32);
  return fract(p.x*p.y);
}
float n(vec2 p){
  vec2 i=floor(p),f=fract(p);
  f=f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);
}
float fb(vec2 p){
  return n(p)*.57+n(p*2.1+5.2)*.29+n(p*4.3+1.7)*.14;
}
// how much a painted colour belongs to fire or to a spell of colour K
float key(vec3 c,vec3 K,float fire){
  float m=max(c.r,max(c.g,c.b));
  vec3 e=c/(m+.001);
  float sat=1.-min(e.r,min(e.g,e.b));
  float hue=dot(normalize(c+.001),normalize(K*K+.02));
  return smoothstep(mix(.52,.34,fire),mix(.82,.66,fire),m)*max(smoothstep(.86,.97,hue)*smoothstep(.18,.42,sat),smoothstep(.86,.98,m)*smoothstep(.8,.92,hue));
}
void main(){
  vec2 s=vec2(gl_FragCoord.x,res.y-gl_FragCoord.y);
  vec2 uv=(s-crop.xy)/crop.zw;
  float e=length((uv-fig.xy)/fig.zw),d=1.-smoothstep(.6,1.35,e),keep=smoothstep(.72,1.02,e);
  uv+=par*mix(-.35,1.,d);
  // drift and wobble of the paint
  vec2 F=vec2(0);
  float w=0.;
  for(int i=0;i<8;i++){
    float k=1.-smoothstep(.3,1.,length((uv-A[i].xy)/A[i].zw));
    k*=mix(1.,keep,B[i].w);
    F+=k*B[i].xy;
    w+=k*B[i].z;
  }
  vec2 q=uv*vec2(1.79,1.);
  float up=t*(1.1+length(F)*22.);
  vec2 wob=(vec2(n(q*13.+vec2(0,up)),n(q*13.+vec2(7.3,up*.8)))+.5*vec2(n(q*29.+vec2(3.,up*1.7)),n(q*29.+vec2(9.,up*1.5)))-.75)*w*1.7*(1.+surge*.8);
  F*=1.+surge*.6;
  float a=fract(t*.3),b=fract(t*.3+.5);
  vec2 v=uv+wob;
  vec3 c=mix(texture2D(T,v-F*(a-.5)).rgb,texture2D(T,v-F*(b-.5)).rgb,abs(2.*a-1.));
  // flickering lights: only where the paint is already bright
  for(int i=0;i<8;i++){
    float r=length((uv-G[i].xy)*vec2(1.79,1.))/G[i].z;
    if(r>1.8)continue;
    float k=exp(-r*r*2.5)*G[i].w;
    float f=.5+.5*sin(t*C[i].w+float(i)*2.1);
    f=mix(f,n(vec2(t*C[i].w,float(i)*9.)),.6);
    c+=c*k*(f-.4)*1.25*smoothstep(.32,.8,max(c.r,max(c.g,c.b)));
    k*=surge*1.3;
    c+=c*k*1.1+C[i].rgb*k*.16;
  }
  // tongues of flame or energy that grow out of painted fire and magic
  for(int i=0;i<6;i++){
    float z=1.-smoothstep(.6,1.,length((uv-L[i].xy)/L[i].zw));
    z*=Q[i];
    if(z<=0.)continue;
    vec2 dir=M[i].xy,per=vec2(-dir.y,dir.x);
    vec3 K=N[i].rgb;
    float fire=N[i].w,al=dot(q,dir),ac=dot(q,per),tt=t*M[i].w;
    float bend=(n(vec2(ac*9.+3.,al*8.-tt*1.1))-.5);
    float lick=fb(vec2(ac*30.+bend*3.2,al*11.-tt*1.9));
    float fine=fb(vec2(ac*44.+bend*6.,al*13.-tt*2.6));
    float m=0.;
    for(int j=0;j<6;j++){
      float hh=(float(j)+.35*(fine-.5)*2.)/5.;
      hh=max(hh,0.);
      if(j==0)hh=0.;
      vec2 o=(-dir*hh+per*bend*hh*1.3)*M[i].z*(1.+surge*1.7);
      float sr=key(texture2D(T,uv+o/vec2(1.79,1.)).rgb,K,fire);
      sr=min(1.,sr*(1.+surge*.5));
      m=max(m,sr*smoothstep(hh*.62,hh*.62+.13,lick)*(1.-hh*.45));
    }
    float fil=pow(1.-abs(2.*fine-1.),5.);
    float ink=max(texture2D(T,uv).r,max(texture2D(T,uv).g,texture2D(T,uv).b));
    float heat=m*(.16+.52*smoothstep(.25,.75,lick)+.24*fil+.34*smoothstep(.45,1.,ink)*key(texture2D(T,uv).rgb,K,fire));
    vec3 fr0=mix(vec3(.62,.09,.01),vec3(1.,.42,.05),smoothstep(.2,.55,heat));
    fr0=mix(fr0,vec3(1.,.8,.3),smoothstep(.5,.85,heat));
    fr0=mix(fr0,vec3(1.,.97,.8),smoothstep(.85,1.2,heat));
    vec3 sp=mix(K*.45,K,smoothstep(.2,.6,heat));
    sp=mix(sp,vec3(1.),smoothstep(.62,1.15,heat)*.85);
    c=mix(c,mix(sp,fr0,fire),z*smoothstep(.06,.4,m)*mix(.42,.7,fire));
    c+=mix(K,vec3(1.,.6,.2),fire)*z*m*fil*mix(.5,.22,fire);
  }
  // light beam from above
  if(beam.y>0.){
    vec2 o=vec2(beam.x,-.12);
    float g=(uv.x-o.x)*1.79/(uv.y-o.y);
    float m=1.-smoothstep(beam.y*.35,beam.y,abs(g));
    float ray=n(vec2(g*9.+t*.25+40.3,t*.12+3.7))*.65+n(vec2(g*23.-t*.4+900.6,t*.2+8.3))*.35;
    c+=c*m*(ray-.42)*(1.1+surge*2.)*smoothstep(1.15,.1,uv.y)+vec3(1.,.86,.55)*m*ray*(.05+surge*.14)*smoothstep(1.,.0,uv.y);
  }
  // dissolve into the painting without the character
  if(veil>0.){
    vec3 g=mix(texture2D(G2,v-F*(a-.5)).rgb,texture2D(G2,v-F*(b-.5)).rgb,abs(2.*a-1.));
    float hm=0.;
    for(int i=0;i<8;i++){
      float an=float(i)*.785;
      vec2 o=vec2(cos(an),sin(an)*1.79)*(mod(float(i),2.)<1.?.004:.0075);
      hm+=smoothstep(.05,.22,length(texture2D(T,uv+o).rgb-texture2D(G2,uv+o).rgb))*.125;
    }
    float nz=fb(q*vec2(7.,5.)+vec2(t*.15,t*.7))*.6+(1.-uv.y)*.4,lv=veil*1.3-.15,gone=smoothstep(nz-.07,nz+.07,lv);
    float edge=(1.-smoothstep(0.,.17,abs(nz-lv)))*hm*(1.-smoothstep(.92,1.,veil));
    c=mix(c,g,gone);
    c=mix(c,vec3(.03,.045,.075),edge*.75);
  }
  // flash of the signature move, then a soft shoulder so highlights keep their colour
  float fr=length((uv-at)*vec2(1.79,1.));
  c+=flashC*flash*(c*1.5+.18)*(.35+exp(-fr*fr*5.));
  vec3 hi=max(c-.72,0.);
  c=min(c,vec3(.72))+.28*(1.-exp(-hi*1.9));
  gl_FragColor=vec4(c,1.);
}
`;
