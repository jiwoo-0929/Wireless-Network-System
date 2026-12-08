import math
import numpy as np
SLOT,SIFS,DIFS,BO=9,16,34,67.5
NDBPS={6:24,12:48,18:72,24:96,36:144,48:192}
ACKRATE={6:6,18:12,36:24}
def tsym(nbytes,rate): return 20+4*math.ceil((16+8*nbytes+6)/NDBPS[rate])
def tack(rate): return tsym(14,ACKRATE[rate])
def tfr(LF,rate): return DIFS+BO+tsym(LF,rate)+SIFS+tack(rate)
def frags(L):
    ip=L+8
    nf=math.ceil(ip/1480)
    sizes=[1480]*(nf-1)+[ip-1480*(nf-1)]
    return [s+20+36 for s in sizes]  # Wi-Fi frame bytes
def status_cost(L,route):
    rates=[6] if route=='R1' else [18,36]
    return sum(tfr(f,r) for f in frags(L) for r in rates)
def short_cost(route):
    rates=[6] if route=='R1' else [18,36]
    return sum(tfr(164,r) for r in rates)
def airtime(L,route,N=10):
    per=(20000/L)*status_cost(L,route)+20*short_cost(route)
    return N*per/1e6
if __name__=='__main__':
    print(tfr(164,6),tfr(1064,6),tfr(1064,18),tfr(1064,36),tfr(164,18),tfr(164,36))
    for L in [100,200,500,1000,1472,1473,2000,2500]:
        print(L, round(100*airtime(L,'R1'),1), round(100*airtime(L,'R2'),1))
    for r in ['R1','R2']:
        Ls=[L for L in range(100,1473) if airtime(L,r)<=0.80]; print(r,'min L',Ls[0])
    print('per robot airtime',airtime(1000,'R1',1),airtime(1000,'R2',1))
    print('80% fleet', 0.8/airtime(1000,'R1',1), 0.8/airtime(1000,'R2',1))
    print('fleet 2.00 cross', 2/0.168, 2/0.16)
    fspl=lambda d:20*math.log10(d/1000)+20*math.log10(5000)+32.44
    pr=lambda d,L=15:20-fspl(d)-L
    print(pr(81),pr(40),pr(10))
    for s in [-66,-82]:
        print('dmax',10**((20-15-s-20*math.log10(5000)-32.44)/20)*1000)
    rho=10/6000
    for kmh in [2.5,5,10]:
        v=kmh/3.6; print(kmh, 2*v*rho*60/math.pi*60)
    for H in [0,3,6,6.40,8]:
        k=10**(H/20); x=(25+75*k)/(1+k); R1=-41.42-20*math.log10(x-25); print(H,round(x,2),round(R1,2),round(R1+72,2))
    # H where serving reaches -72
    x=25+10**((72-41.42)/20); print('xth',x, 20*math.log10((x-25)/(75-x)))
