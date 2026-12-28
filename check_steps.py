"""Tests of the finite steps of PROOF.md: Step 1 on real graphs, the estimate of Step 2 in exact
arithmetic, the digit decompositions of Section 5. No 'assert'; exits with 1 on any failure."""
import sys, itertools, random, time
from fractions import Fraction
from math import comb, log, exp, floor
T0=time.time(); LIMIT=600
def fail(m): print('FAIL:',m); sys.exit(1)
def container(n,adj,D,S):
    """Kleitman-Winston run guided by the set S (bit mask); returns (T,C)."""
    A=(1<<n)-1; T=0
    while True:
        best=-1; bd=-1; x=A
        while x:
            v=(x&-x).bit_length()-1; x&=x-1
            d=bin(adj[v]&A).count('1')
            if d>bd: bd=d; best=v
        if bd<D: break
        if S>>best&1: T|=1<<best; A&=~(adj[best]|1<<best)
        else: A&=~(1<<best)
    return T,A|T
def independents(n,adj):
    out=[0]
    for v in range(n): out+= [I|1<<v for I in out if not I&adj[v]]
    return out
def test_graph(n,edges):
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    ind=independents(n,adj)
    for D in range(1,n+1):
        q=n//(D+1); fam=set()
        for I in ind:
            T,C=container(n,adj,D,I)
            if I&~C: return 'independent set not contained'
            if bin(T).count('1')>q: return 'fingerprint too large'
            if container(n,adj,D,T)!=(T,C): return 'container not determined by T'
            for v in range(n):
                if C>>v&1 and bin(adj[v]&C).count('1')>=D: return 'degree too large'
            fam.add(C)
        if len(fam)>(n+1)**q: return 'too many containers'
    return None
cnt=0
for n in range(1,6):
    P=list(itertools.combinations(range(n),2))
    for m in range(1<<len(P)):
        e=test_graph(n,[P[i] for i in range(len(P)) if m>>i&1]); cnt+=1
        if e: fail(e)
rng=random.Random(753)
for _ in range(120):
    n=rng.randint(8,13); p=rng.choice([.1,.3,.5,.8])
    e=test_graph(n,[x for x in itertools.combinations(range(n),2) if rng.random()<p]); cnt+=1
    if e: fail(e)
    if time.time()-T0>LIMIT: fail('time limit')
print('Step 1: containers correct on',cnt,'graphs, all D and all independent sets')
# control that must be rejected: "degree less than D-1" is false for some graph
def deg_ok(n,edges,D,bound):
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    return all(bin(adj[v]&C).count('1')<bound for I in independents(n,adj) for C in [container(n,adj,D,I)[1]] for v in range(n) if C>>v&1)
C5=[(i,(i+1)%5) for i in range(5)]
if not deg_ok(5,C5,3,3) or deg_ok(5,C5,3,2): fail('control for Step 1')
print('  control: the bound D is accepted and D-1 is rejected on the 5-cycle with D = 3')
# Step 2: P(v not served) >= (1 - t/(P-s+1))^s, exactly
c2=0
for k in range(1,6):
    for s in range(1,13):
        P=2*k*s
        for t in range(0,P-s+1):
            left=Fraction(comb(P-t,s),comb(P,s)); right=(1-Fraction(t,P-s+1))**s
            c2+=1
            if left<right: fail('Step 2 estimate %s'%((k,s,t),))
        if Fraction(P-s+1,P)<1-Fraction(1,2*k): fail('Step 3 factor')
    if (1-Fraction(1,2*k))**k<Fraction(1,2): fail('Bernoulli')
print('Step 2: estimate exact on',c2,'triples')
if Fraction(comb(12-6,4),comb(12,4))>=(1-Fraction(6,12))**4: fail('control for Step 2')
print('  control: the same estimate with P in place of P-s+1 is false (P=12, s=4, t=6) and is rejected')
# Section 5: digit decompositions
for r,tm in ((2,7),(3,4)):
    for t in range(1,tm+1):
        W=list(itertools.product(range(r),repeat=t)); n=len(W); seen=0
        G=[[] for _ in range(t)]
        for a,b in itertools.combinations(range(n),2):
            G[next(i for i in range(t) if W[a][i]!=W[b][i])].append((a,b)); seen+=1
        if seen!=n*(n-1)//2 or sum(map(len,G))!=seen: fail('not a decomposition')
        for j in range(1,t+1):
            m=r**(t-j)
            comp={}
            for a in range(n): comp.setdefault(W[a][:j-1],[]).append(a)
            E=set(G[j-1])
            if len(E)!=len(comp)*comb(r,2)*m*m: fail('edge count')
            for c in comp.values():
                if len(c)!=r*m: fail('component size')
                for a,b in itertools.combinations(c,2):
                    if ((a,b) in E)!=(W[a][j-1]!=W[b][j-1]): fail('not complete multipartite')
print('Section 5: the digit decompositions are decompositions into copies of complete r-partite graphs')
for t in range(1,3001):
    # r=2: 2^(t-j+1) * 2^-(t-j+2) < 1 always; the sum of ch-1 is t(t+1)/2
    if sum(t-j+1 for j in range(1,t+1))!=t*(t+1)//2: fail('sum')
for u in range(1,400):
    s=floor(u*log(3)/log(1.5))+1
    if not 3**u*2**s<3**s: fail('r=3 list size %d'%u)
print('Section 5: list sizes checked (r = 3 in integers, exponents up to 399)')
print('check_steps: OK, %.1f s'%(time.time()-T0))
