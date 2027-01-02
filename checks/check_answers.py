"""Tính lại đáp số bằng số của các bài tập và ví dụ, in theo thứ tự chương. So sánh với solutions/exercises-and-solutions.pdf. Một số dòng ứng với bài đã bỏ khỏi sách."""
import numpy as np
from scipy.constants import h,hbar,c,k,e,m_e,m_p,m_n,u,epsilon_0 as eps,alpha,G,g,physical_constants as pc,N_A
from scipy.optimize import brentq,minimize,minimize_scalar
from scipy.special import ai_zeros,zeta
from scipy.integrate import quad
a0=pc['Bohr radius'][0]; Ry=pc['Rydberg constant'][0]; Ha=pc['Hartree energy in eV'][0]; muB=pc['Bohr magneton'][0]
yr=3.156e7; ke=e*e/(4*np.pi*eps); mmu=pc['muon mass'][0]
def P(t,*v): print(f"{t:<34}",*[f"{x:.5g}" if isinstance(x,(float,int,np.floating)) else x for x in v])
print("== 1"); T=2.72548; P("CMB lmax mm, numax GHz, c/lmax GHz, n/cm3",2.897772e-3/T*1e3,2.821439*k*T/h/1e9,c/(2.897772e-3/T)/1e9,16*np.pi*zeta(3)*(k*T/h/c)**3/1e6)
P("cho doi co dien 1uW/m2, 1e-20m2, 2.29eV: s, ngay",2.29*e/1e-26,2.29*e/1e-26/86400); P("21 as: nm",c*21e-18*1e9); P("Duane-Hunt 35kV A",h*c/(35e3*e)*1e10)
P("Compton 135",h/m_e/c*(1-np.cos(np.radians(135)))*1e12)
P("la cay: kJ/mol photon 680nm, hieu suat",N_A*h*c/680e-9/1e3,2805/(48*N_A*h*c/680e-9/1e3)); NS=4*np.pi*1.496e11**2*1360*500e-9/h/c; P("sao: N photon/s, nam anh sang",NS,np.sqrt(NS*.4e-4/4/np.pi/1000)/9.461e15)
print("== 2"); P("Rutherford 7.7MeV Au fm",2*79*ke/(7.7e6*e)*1e15)
RH=lambda M:Ry/(1+m_e/M); mD=pc['deuteron mass'][0]; lam=lambda R:1/(R*5/36)*1e9; P("Ha H, D, hieu nm",lam(RH(m_p)),lam(RH(mD)),lam(RH(m_p))-lam(RH(mD)))
P("Ps: E eV, 1S2S nm, tau ps",Ry*h*c/e/2,1/(Ry/2*.75)*1e9,2*hbar/(alpha**5*m_e*c**2)*1e12)
P("H109a GHz; tan so quy dao n=109,110",RH(m_p)*c*(1/109**2-1/110**2)/1e9,2*RH(m_p)*c/109**3/1e9,2*RH(m_p)*c/110**3/1e9); P("ban kinh n=109 um",109**2*a0*1e6)
print("== 3"); M=720.66*u; l=h/M/220; P("C60 pm, urad, um",l*1e12,l/1e-7*1e6,l/1e-7*1.2*1e6); P("25 kDa, 53 fm: v",h/(25000*u*53e-15))
for V in(200e3,):P("200kV pm tuong doi, khong",h/np.sqrt(2*m_e*e*V*(1+e*V/2/m_e/c**2))*1e12,h/np.sqrt(2*m_e*e*V)*1e12)
P("loang gap doi: e 0.1nm; 1g 1um (s, nam)",np.sqrt(3)*2*m_e*1e-20/hbar,np.sqrt(3)*2*1e-3*1e-12/hbar,np.sqrt(3)*2*1e-3*1e-12/hbar/yr)
kk=4*np.log(2)*hbar/e; P("dE dt FWHM eV fs; 43as, 250as eV; T/2 800nm fs",kk*1e15,kk/43e-18,kk/250e-18,.5*800e-9/c*1e15)
pp=hbar/1e-14*np.pi; P("dt trong hat nhan L=1e-14 (p=pi hbar/L) MeV e",(np.sqrt((pp*c)**2+(m_e*c*c)**2)-m_e*c*c)/e/1e6); P("dt: p=hbar/2/(R=5fm) MeV",(np.sqrt((hbar/2/5e-15*c)**2+(m_e*c*c)**2)-m_e*c*c)/e/1e6)
lm=1.445e-10; th=np.arcsin(lm/2/1.9201e-10); d,a=.035,.002; P("COW q, theta",4*np.pi*lm*g*m_n**2/h**2*d*(d+a*np.cos(th))*np.tan(th),np.degrees(th))
print("== 4"); m=.067*m_e;V0=.3*e;L=10e-9; z0=L/2*np.sqrt(2*m*V0)/hbar; P("GaAs z0, so muc",z0,int(np.floor(2*z0/np.pi))+1)
r=[]; 
for n in range(int(2*z0/np.pi)+1):
    f=(lambda z:z*np.tan(z)-np.sqrt(z0**2-z**2)) if n%2==0 else (lambda z:-z/np.tan(z)-np.sqrt(z0**2-z**2)); lo=n*np.pi/2+1e-9; hi=min((n+1)*np.pi/2-1e-9,z0); r.append(brentq(f,lo,hi))
P("GaAs En meV",*[2*(hbar*z/L)**2/m/e*1e3*1. for z in r]); P("vo han E1",(np.pi*hbar/L)**2/2/m/e*1e3)
Ts=lambda E,V,d:1/(1+V*V*np.sinh(np.sqrt(2*m_e*(V-E)*e)/hbar*d)**2/4/E/(V-E)); K=lambda x:np.sqrt(2*m_e*x*e)/hbar
P("rao 5eV,E=2,1nm: dung, xap xi, exp",Ts(2,5,1e-9),16*2*3/25*np.exp(-2*K(3)*1e-9),np.exp(-2*K(3)*1e-9)); P("0.2nm",Ts(2,5,2e-10),16*2*3/25*np.exp(-2*K(3)*2e-10))
P("STM 4.5eV: ti so 0.1nm, dz 1% pm",np.exp(-2*K(4.5)*1e-10),.01/2/K(4.5)*1e12)
Ip=15.76
for I in(1e14,.5e14,2e14):
    E=np.sqrt(2*I*1e4/eps/c); Up=e*e*E*E/4/m_e/(2*np.pi*c/800e-9)**2/e; P(f"Ar I={I:.1e}: E V/nm, rong nm, mu, xs, Up, gamma",E/1e9,Ip/E*1e9,4*np.sqrt(2*m_e)*(Ip*e)**1.5/3/hbar/e/E,np.exp(-4*np.sqrt(2*m_e)*(Ip*e)**1.5/3/hbar/e/E),Up,np.sqrt(Ip/2/Up)); P("  cutoff eV, bac",Ip+3.17*Up,(Ip+3.17*Up)/(h*c/800e-9/e))
P("BS Ar: E=Ip^2/4 au -> I W/cm2; H", 3.509e16*((Ip/Ha)**2/4)**2,3.509e16/256)
best=(0,)
for ph in np.radians(np.arange(.5,89.5,.1)):
    # E=cos wt; v=-(sin t - sin ph); x=cos t-cos ph+(t-ph) sin ph
    t=np.linspace(ph+1e-3,ph+2*np.pi,20000); x=np.cos(t)-np.cos(ph)+(t-ph)*np.sin(ph); s=np.where(x[1:]*x[:-1]<0)[0]
    if len(s): tr=t[s[0]]; ek=2*(np.sin(tr)-np.sin(ph))**2; best=max(best,(ek,np.degrees(ph),np.degrees(tr),(tr-ph)/2/np.pi*800e-9/c*1e15))
P("Ek max/Up, pha, pha ve, fs",*best)
z=-ai_zeros(4)[0]; zg=(hbar**2/2/m_n**2/g)**(1/3); P("neutron z um",*(z*zg*1e6)); P("E peV",*(z*zg*m_n*g/e*1e12))
mR=86.909*u; vb,vi=5.1e-3,4.1e-3; vk=np.sqrt(vb**2-vi**2); w=np.sqrt(np.pi/2)*1.3e-6; P("Rb E nK, V nK, 1/k um, t tu do ms, t ham ms, exp(-2kd)",mR*vi**2/2/k*1e9,mR*vb**2/2/k*1e9,hbar/mR/vk*1e6,w/vi*1e3,w/vk*1e3,np.exp(-2*mR*vk/hbar*w))
def brus(R): return 1.74+hbar**2*np.pi**2/2/R**2*(1/.13+1/.45)/m_e/e-1.786*ke/(10.2*R)/e
for D in(2,3,4,5,6):P(f"CdSe D={D}nm eV, nm",brus(D/2*1e-9),h*c/e/brus(D/2*1e-9)*1e9)
P("D cho 530, 630nm",*[2e9*brentq(lambda R:brus(R)-h*c/e/L,.5e-9,2e-8) for L in(530e-9,630e-9)])
Ts_=1.57e7; mr=m_p/2; EG=2*mr*c*c*(np.pi*alpha)**2/e; kT=k*Ts_/e; P("EG keV,kT keV,E0 keV,exp(kT),exp(E0), rao 1.7fm MeV, T co dien",EG/1e3,kT/1e3,(EG*kT*kT/4)**(1/3)/1e3,np.exp(-np.sqrt(EG/kT)),np.exp(-np.sqrt(EG/(EG*kT*kT/4)**(1/3))),ke/1.7e-15/e/1e6,ke/1.7e-15/k/1.5)
print("== 5"); P("1s trong proton e, mu, ti le",4/3*(.84e-15/a0)**3,4/3*(.84e-15/a0*(1/(1/mmu+1/m_p))/(1/(1/m_e+1/m_p)))**3,(1/(1/mmu+1/m_p))/(1/(1/m_e+1/m_p))); P("1s r>2a0",13*np.exp(-4))
P("rp fm",np.sqrt((206.0336+.0332-202.3706)/5.2275)); f=2466061413187035.; P("1S2S Hz Rydberg, lech, tuong doi",.75*RH(m_p)*c,f-.75*RH(m_p)*c,(f-.75*RH(m_p)*c)/f)
P("cau truc tinh te 1S-2S GHz (alpha^2)",(alpha**2*Ry*c*(1/4-5/64))*1/1e9)
F=808/5.14220674e9; cm=219474.63; P("Stark yen ngua cm-1, n vuot, E30",-2*np.sqrt(F)*cm,np.sqrt(109677.6/(2*np.sqrt(F)*cm)),-109677.6/900)
P("Stark bac 1, n=30: meV (4 trang thai); dinh rao meV",*[(-.5/900+1.5*30*q*F)*Ha*1e3 for q in(-29,-27,-25,-23)],-2*np.sqrt(F)*Ha*1e3)
print("== 6"); P("Zeno n=1,2,4,8,16,32,64",*[.5*(1-np.cos(np.pi/n)**n) for n in(1,2,4,8,16,32,64)]); P("48 m ns; Imin/Imax V=.94",48/c*1e9,.06/1.94); P("IFM N=2,5,10,50",*[np.cos(np.pi/2/n)**(2*n) for n in(2,5,10,50)]); P("NH3 eV, ps",h*23.87e9/e,1/23.87e9/2*1e12)
print("== 7"); P("SG mm moi phia, v",muB*1000*.035**2/2/(4*k*1320)*1e3,np.sqrt(4*k*1320/107.87/u)); gn=1.83247171e8
for l_ in(1.445,1.82):P(f"n 4pi G cm lam={l_}",4*np.pi*h/m_n/(l_*1e-10)/gn*1e6)
P("CO r nm",np.sqrt(h/8/np.pi**2/(115.271e9/2)/(12*15.9949/(27.9949)*u))*1e9,"nhiet do hf/k",h*115.271e9/k)
gp=2.6752218e8; x=gp*hbar*1.5/k/310; P("MRI MHz, phan cuc, rong/mm3",gp*1.5/2/np.pi/1e6,x/2,x/2*6.69e19)
print("== 8"); A=2.876e-15; P("21cm tau nam; N cho 1/s",1/A/yr,1/A); P("dong ho 1mm; mHz",g*1e-3/c**2,g*1e-3/c**2*c/698e-9*1e3)
P("Zeeman 630.25 g2.5 .3T pm",muB*.3*2.5/h/c*(630.25e-9)**2*1e12)
def gam(Q,Z,A):
    R=1.2e-15*((A-4)**(1/3)+4**(1/3)); E=Q*1e6*e; mu=4.0015*(A-4)/A*u; b=2*(Z-2)*ke/E; s=R/b; return 2*np.sqrt(2*mu*E)/hbar*b*(np.arccos(np.sqrt(s))-np.sqrt(s*(1-s))),R*1e15,b*1e15,np.sqrt(2*E/mu)/2/R
for nme,Q,Z,A_,th_ in(("Po212",8.954,84,212,2.99e-7),("Th232",4.082,90,232,1.405e10*yr)):
    g_,R,b,fr=gam(Q,Z,A_); P(nme+" 2G,R,b, log T1/2 tinh, do",g_,R,b,np.log10(np.log(2)/fr)+g_/np.log(10),np.log10(th_))
w=.375*Ha*e/hbar; P("2p A, tau ns",4*alpha*w**3/3/c**2*(2**15/3**10)*a0**2,1e9/(4*alpha*w**3/3/c**2*(2**15/3**10)*a0**2)); P("Gauss H eV",-4/3/np.pi*Ha); P("MQT 5GHz mK",hbar*2*np.pi*5e9/2/np.pi/k*1e3)
print("== 9"); P("He bac0,1,bp,dung eV; ion hoa bp, dung",-4*Ha,-2.75*Ha,-(27/16)**2*Ha,-2.903724*Ha,((27/16)**2-2)*Ha,.903724*Ha); P("H- 1 zeta Ha",-(11/16)**2)
def Hm(p):
    a,b=p; N=lambda s:8*np.pi/s**3
    # f=e^{-a r1-b r2}+doi cho
    S=2*((np.pi/a**3)*(np.pi/b**3)+(8*np.pi/(a+b)**3)**2)
    s=a+b; I=lambda q:np.pi/q**3; O=8*np.pi/s**3
    T=2*((a*a/2+b*b/2)*I(a)*I(b)+O*(-b*b/2*O+b*4*np.pi/s**2)*2)
    V=-2*((a+b)*I(a)*I(b)+2*O*4*np.pi/s**2)
    J=I(a)*I(b)*a*b/(a+b)*(1+a*b/(a+b)**2); Kx=(np.pi**2)*20/(s**5)*1.
    return (T+V+2*(J+Kx))/S
q=minimize(Hm,[1.04,.28],method="Nelder-Mead"); P("H- 2 zeta: a,b,E",*q.x,q.fun,"ai luc eV",(-.5-q.fun)*Ha); P("  kiem: He 1 zeta",Hm([27/16,27/16]))
n=1e9/2/u; pf=hbar*(3*np.pi**2*n)**(1/3); P("lun trang 1e9: EF MeV, kT 1e7K keV",(np.sqrt((pf*c)**2+(m_e*c*c)**2)-m_e*c*c)/e/1e6,k*1e7/e/1e3)
D=1/6-(1+1/4)/2/np.pi**2; X=(16/9/np.pi**2)**2; P("<(x1-x2)^2>/a2 pb, bos, fer; can",D,D-2*X,D+2*X,*np.sqrt([D,D-2*X,D+2*X])); P("He 2s singlet-triplet eV; tau",20.6158-19.8196,7870/3600)
print("== 10"); P("Au v/c, gamma",79*alpha,1/np.sqrt(1-(79*alpha)**2)); P("Zeff Li Na K Rb Cs",*[n*np.sqrt(E/13.6057) for n,E in((2,5.3917),(3,5.1391),(4,4.3407),(5,4.1771),(6,3.8939))]); P("Hf/Zr khoi luong",178.486/91.224)
P("E1s Z=118: v/c, lien ket keV Dirac, Bohr",118*alpha,511*(1-np.sqrt(1-(118*alpha)**2)),13.6057*118**2/1e3); P("Moseley Co Ni Cu keV",*[.75*13.6057*(Z-1)**2/1e3 for Z in(27,28,29)])
print("== 11"); P("1.3km us; sigma; PM sigma; trung binh",1300/c*1e6,.42/.2,1.46/.04,5.46/6); P("V tu F=.8; S",2*.8-1,2*np.sqrt(2)*.6); P("2sqrt(1+s2) a=15do,30",*[2*np.sqrt(1+np.sin(np.radians(2*a))**2) for a in(15,30)])
print("== 12"); P("transmon f01, f12",np.sqrt(8*50)*.25-.25,np.sqrt(8*50)*.25-.5); 
for t in(1e-6,1e-10,1e-12): d_=7+2*np.log(.00143/t)/np.log(2.14); dd=int(np.ceil((d_-1)/2)*2+1); P(f"d cho {t}",d_,dd,2*dd*dd-1)
hb=lambda q:-q*np.log2(q)-(1-q)*np.log2(1-q); P("BB84 nguong; Q=5%",brentq(lambda q:1-2*hb(q),.01,.3),1-2*hb(.05)); P("Grover 3q",*[np.sin((2*j+1)*np.arcsin(8**-.5))**2 for j in(1,2,3)]); P("41,52 dB; soi 1400km dB",10**-4.1,10**-5.2,.2*1400); P("0.999^1000",.999**1000); P("NV 1uT kHz",28.03e9*1e-6/1e3)
print("== 13"); P("p0 Pa, mbar",k*300/(2*.22*1e-16),k*300/(2*.22*1e-16)/100); ph=lambda d:G*1e-28*2.5/hbar/d; P("Bose pha",ph(2e-4),ph(4.5e-4),ph(7e-4),ph(2e-4)-ph(4.5e-4),ph(7e-4)-ph(4.5e-4),"tong",ph(2e-4)+ph(7e-4)-2*ph(4.5e-4)); P("GRW 25000: toc do, tich",25000**2*1e-16,25000**2*1e-16*7e-3,25000**2*1e-8*7e-3)
print("== 8, bổ sung: dịch chuyển Lamb và hiệu ứng Zeeman")
mub=muB/e*1e6; h_u=h/e*1e6                               # ueV/T và ueV/Hz
Lw=np.log(m_e*c*c/(16.64*Ry*h*c)); P("Welton 2s: MHz; do lech fm",4/(3*np.pi)*alpha**5*m_e*c*c/h/8/1e6*Lw,np.sqrt(2*alpha/np.pi*Lw)*hbar/m_e/c*1e15)
lamb=1057.845e6*h_u
gam=Ry*h*c/e/4*alpha**2/16*1e6
f=lambda b: lamb-b-(2*gam+b/2-np.sqrt(4*gam*gam+2/3*gam*b+b*b/4)); b=brentq(f,.1,10); P("2s-2p cat nhau: B chinh xac, tuyen tinh (T)",b/mub,.75*lamb/mub)
for l,t in((588.995e-9,"Na 589.0"),(656.28e-9,"H alpha")): P(f"Zeeman {t}: pm/T",l*l/h/c*muB*1e12)
ma=4.00260325; P("Be8->2a, 3a-C12, Hoyle MeV",(8.005305-2*ma)*931.494,(3*ma-12)*931.494,7.654-(3*ma-12)*931.494)
print("== Các bài thêm ở lần rà soát cuối (số bài xem trong solutions/exercises-and-solutions.pdf)")
MHe=6.6446573e-27; R_=lambda M:Ry/(1+m_e/M); P("Pickering: 4R_He/R_H, vach He+ nm",4*R_(MHe)/R_(m_p),1e9/(4*R_(MHe)*(1/16-1/36)))
b=brentq(lambda u_:np.sin(u_)**2/u_**2-.5,1,2); P("Mot khe 70 nm: dp b/h, dp, dv mm/s",2*b*2/2/np.pi,2*b*2*hbar/70e-9,2*b*2*hbar/70e-9/1.40e-24*1e3)
mu=1.627e-27; K_=mu*(2*np.pi*c*288600)**2; P("HCl: k N/m, DCl cm-1, 0->2",K_,2886/np.sqrt(1.944),2*2886)
P("Phan biet hai photon 45 do: sai it nhat",(2-np.sqrt(2))/4); P("Ehrenfest: dien tu 1s, vien bi",3*.75/2.25,3*(1e-10/6.4e6)**2)
P("Delta: ti so tiet dien",1/(1/3)); dE=h*c/e*(1/139.376e-9-1/140.277e-9); d1=alpha**4*m_e*c*c/108/e; P("Si IV: meV, zeta, dlambda nm, lech pm",dE*1e3,(dE/d1)**.25,.901*3.5,.901*3.5*2e-5*1e3)
f=13.605693*e/h*(1/21**2-1/22**2); w=2*np.pi*f; d2=(e*a0)**2*22**4/2; P("n=22: GHz, mm, tau ms",f/1e9,c/f*1e3,3*np.pi*eps*hbar*c**3/w**3/d2*1e3)
P("NaCl: eV, nm, eV; K+Br2 nm",5.14-3.61,1.44/(5.14-3.61),1.44/.236-1.53,1.44/(4.34-2.5)); q=(3.7-2.4)/(79**2-47**2); P("Ag, Au: k, E0, giam",q,3.7+47**2*q,47**2*q,79**2*q)
P("Quark top: S cuc dai",2*np.sqrt(2)*.537); P("Shor: 427/512, 171/512, UCLN",427/512,171/512,float(np.gcd(7,21)),float(np.gcd(9,21)))
P("Yukawa: fm, m; Hall ohm, Wb",197.327/139.57,1.97327e-7/1e-18,h/e**2,h/2/e)
