"""Numerical tests of the inequalities of Sections 3-5 and of the Main Lemma for very large n, in logarithms.
Independent of check_steps.py. No 'assert'; exits with 1 on any failure."""
import sys, math, time
t0=time.time(); LIMIT=300
def clock():
    if time.time()-t0>LIMIT: fail('time limit')
def fail(m): print('FAIL:',m); sys.exit(1)
L2=math.log(2)
def phi(a): return -math.log(-math.expm1(-a)) if a<700 else 0.0
# a*phi(a) <= ln^2 2
mx=max((a*phi(a),a) for a in (i/20000 for i in range(1,600000)))
if mx[0]>L2*L2+1e-12 or abs(mx[1]-L2)>1e-3: fail('a*phi(a)')
print('max of a*phi(a) = %.9f at a = %.4f; ln^2 2 = %.9f, ln 2 = %.4f'%(mx[0],mx[1],L2*L2,L2))
g=[(40*k**6)**(1/k) for k in range(1,400)]
if max(g)>51 or any(g[i+1]>g[i] for i in range(1,398)): fail('(40k^6)^(1/k)')
for n in range(2,100000):
    if math.log(n+1)>2*math.log(n): fail('ln(n+1)')
print('(40k^6)^(1/k) <= %.2f'%max(g))
def slack(T,groups,h,lemma=True):
    """ln(left side) - ln(right side) of the Main Lemma; n = e^T, groups = [(s, multiplicity)]."""
    k=sum(m for _,m in groups); S=sum(s*m for s,m in groups)
    left=sum(m*phi(h/s) for s,m in groups)
    return left-(T-h-(math.log(20*k*k*S*(T+1e-9)) if lemma else 0))
hs=[x/100 for x in range(2,120,2)]
worst=9e99
for t in (10,30,100,300,1000,3000,10000):
    for r in (2,3):
        T=t*math.log(r); q=math.log(r)/math.log(r/(r-1))
        gr=[(math.floor(u*q)+1,1) for u in range(1,t+1)]
        for x in hs:
            v=slack(T,gr,x*T); worst=min(worst,v)
            if v<0: fail('Main Lemma against digits r=%d t=%d'%(r,t))
print('Main Lemma holds for the digit decompositions, r = 2, 3 and up to 10000 digits; least slack %.2f'%worst)
# the graphs of [T]: k graphs on 2^(ki) vertices, all choice numbers at most (62k+2)2^i
for k in (2,3,5,10,30,100,300):
    for i in (1,3,10,30,100):
        T=k*i*L2; s=(62*k+2)*2.0**i
        for h in [0.5,1,2,k/2,k,2*k]+[x*T for x in hs]:
            if slack(T,[(s,k)],h)<0: fail('Main Lemma against [T]')
print('Main Lemma holds for the decompositions of [T]')
# controls that must be rejected: impossible covers
bad=[('digits with choice numbers divided by 4',10000*L2,[(max(2,(u+1)//4),1) for u in range(1,10001)]),
     ('k graphs with choice number n^(1/k), k = 100, n = 2^2000',2000*L2,[(2**20,100)]),
     ('0.9*log2(n) graphs with choice number 0.2*log2(n)',10000*L2,[(2000,9000)])]
for name,T,gr in bad:
    if min(slack(T,gr,h) for h in [100]+[x*T for x in hs])>=0: fail('control accepted: '+name)
    print('  control rejected as it must be:',name)
# Section 7: log2(n)/2 graphs with choice number log2(n)/2 pass for every h (without the lower order terms)
for x in range(1,2000):
    if slack(1000*L2,[(500,500)],x/1000*1000*L2,False)<-1e-9: fail('Section 7')
print('Section 7: the sum log2(n)^2/4 cannot be excluded by the Main Lemma')
clock()
# Theorem 2 (ii): the inequality (*) for beta = (0.46, 0.8), nu = (0.46, 0.061)
if not 6714**40*2**23>=10**160: fail('2^(-0.575) <= 0.6714')
if not 3286**500*2**803>=10**2000: fail('0.3286 >= 2^(-1.606)')
if not 460*1606+61000<800000: fail('g(0.8) > 0')
if not (0.521/(0.8*0.69)<1 and L2>0.69): fail("g' > 0")
if 46*54*10+61*20!=26060: fail('0.2606')
def psi(y): return phi(y*L2)/L2
def star(be,nu,xs):
    return min(x-sum(n*psi(b/x) for b,n in zip(be,nu) if b<=x) for x in xs)
XS=[i/10000 for i in range(4600,60000)]+[6*1.01**i for i in range(3000)]
m=star((.46,.8),(.46,.061),XS)
m8=star((.46,.8),(.46,.061),[x for x in XS if x>=.8])
if m<-1e-12 or m8<=0: fail('(*)')
print('Theorem 2 (ii): (*) holds; numbers checked in integers, least slack on a grid %.6f (0 at x = 0.46), %.6f for x >= 0.8'%(abs(m),m8))
if star((.46,.8),(.46,.07),XS)>=0: fail('control accepted: second weight 0.07')
print('  control rejected as it must be: second weight 0.07 in place of 0.061')
# numerical evidence for Section 7: more values of beta
be=[.412]+[i/100 for i in range(45,100)]; nu=[]
for i,b in enumerate(be): nu.append(b-sum(nu[l]*psi(be[l]/b) for l in range(i)))
if min(nu)<0 or star(be,nu,sorted(be+XS[::20]))<-1e-9: fail('many weights')
print('  numerical evidence only: with %d values of beta the constant is %.4f'%(len(be),sum(n*(1-b) for b,n in zip(be,nu))))
clock()
# lower bound of Theorem 2 (i) as the lemma gives it, for growing n: best h, sum of s_j >= ...
for t in (10**3,10**4,10**5,10**6,10**8):
    T=t*L2; b=max(h*(T-h-math.log(20*(T*T)**2*2*T*T*2*T))/(L2*L2) for h in (x/1000*T for x in range(1,1000)))
    print('  log2 n = %-9d lower bound for the sum of the choice numbers / log2(n)^2 >= %.4f'%(t,b/t**2))
clock()
print('check_bounds: OK, %.1f s'%(time.time()-t0))
