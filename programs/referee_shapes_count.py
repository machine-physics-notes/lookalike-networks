"""A referee's count of the networks, made in another way than the list of this repository.

Written on 27 December 2026 by a fresh referee session of Claude Opus 5.6 (made by Anthropic).  It had the pages of this repository and the stored outputs and was asked to
count the networks with a program that shares no code with ours.  Published as the referee wrote it, with two changes by us: this opening comment, and the option cache=True
taken out of the eight lines that begin with @njit (with it every run after the first in the same folder stopped with an error of the compiler).

What it does.  The terminals are the points 0 and 1.  Beside the network it keeps one more wire between the terminals in mind, the root wire, which is not stored.  Level by
level it adds one wire to every kept network, between two points already there or to a new point, drops what can no longer lead to a network in which every wire lies on a way
(more than 2 (M - m) points other than the terminals at which fewer than two wires end), and keeps one network of each kind by a canonical form of its own (canon).  For every
kept network it finds whether every wire lies on a way from terminal to terminal (with the root wire the network stays in one piece when any one point is taken out), whether
every wire carries current (potentials in whole numbers, function potentials), and whether some single cut reverses the current in another wire.
At the end it holds its own list against a count that needs no list: the number of drawings on numbered points of its networks with every wire on a way must equal, for every
number of points, the number that follows from the count of labelled graphs which stay in one piece when any one point is taken out (function blocks).

usage: python referee_shapes_count.py M          (M = 11: about three minutes of processor time)
Needs numpy and numba.  It prints one line for each number of wires, appends the same lines to a file report.md, and writes its networks with current in every wire as
shapes_M_m.npy, all in the folder where it is started.
"""
import sys, time, itertools
from math import comb, factorial
from fractions import Fraction
import numpy as np
from numba import njit
M=int(sys.argv[1]); N=M+1; L=N*(N-1)//2      # most points: a connected thing with M wires + root wire
t0=time.process_time()

@njit
def refine(A,n,col):
    # stable, isomorphism-invariant ranks. col: 0..k-1 = position-ordered classes
    k=0
    for v in range(n):
        if col[v]+1>k:k=col[v]+1
    sig=np.zeros((n,n+1),np.int64)
    while True:
        for v in range(n):
            sig[v,0]=col[v]
            r=np.empty(n,np.int64)
            for u in range(n): r[u]=col[u]*64+A[v,u]
            r.sort()
            for u in range(n): sig[v,u+1]=r[u]
        new=np.zeros(n,np.int64)
        kk=0
        order=np.arange(n)
        for i in range(1,n):            # insertion sort on signature
            x=order[i]; j=i-1
            while j>=0:
                y=order[j]; c=0
                for q in range(n+1):
                    if sig[y,q]!=sig[x,q]:
                        c=1 if sig[y,q]>sig[x,q] else -1
                        break
                if c<=0: break
                order[j+1]=y; j-=1
            order[j+1]=x
        for i in range(n):
            if i>0:
                a=order[i-1]; b=order[i]
                for q in range(n+1):
                    if sig[a,q]!=sig[b,q]:
                        kk+=1; break
            new[order[i]]=kk
        kk+=1
        for v in range(n): col[v]=new[v]
        if kk==k: return k
        k=kk

@njit('int64(int64[:,:],int64,int64[:],uint8[:],boolean[:])')
def search(A,n,col,best,have):
    """number of numberings that reach the least code; best holds that code"""
    k=refine(A,n,col)
    if k==n:
        inv=np.zeros(n,np.int64)
        for v in range(n): inv[col[v]]=v
        c=0; p=0
        code=np.zeros(best.shape[0],np.uint8)
        for j in range(1,n):
            for i in range(j):
                code[p]=A[inv[i],inv[j]]; p+=1
        if not have[0]: c=-1
        else:
            for q in range(p):
                if code[q]!=best[q]:
                    c=-1 if code[q]<best[q] else 1
                    break
        if c<0:
            best[:]=code; have[0]=True
            return -1            # marks: new best, count restarts at 1
        return 1 if c==0 else 0
    size=np.zeros(n,np.int64)
    for v in range(n): size[col[v]]+=1
    cell=0
    while size[cell]<2: cell+=1
    total=0; fresh=False
    done=np.zeros(n,np.bool_)
    for v in range(n):
        if col[v]!=cell or done[v]: continue
        w=0
        for u in range(v,n):     # u is a twin of v if exchanging the two changes nothing
            if col[u]!=cell or done[u]: continue
            ok=True
            for x in range(n):
                if x!=u and x!=v and A[u,x]!=A[v,x]: ok=False;break
            if ok: done[u]=True; w+=1
        c2=np.empty(n,np.int64)
        for u in range(n):
            c2[u]=col[u]+1 if (col[u]>cell or (col[u]==cell and u!=v)) else col[u]
        r=search(A,n,c2,best,have)
        if r<0: total=-r*w; fresh=True
        else: total+=r*w
    return -total if fresh else total

@njit
def canon(A,n,out):
    col=np.ones(n,np.int64); col[0]=0; col[1]=0
    if n==2: col[:]=0
    out[:]=0
    r=search(A,n,col,out,np.zeros(1,np.bool_))
    return -r if r<0 else r

@njit
def unpack(code,A):
    N=A.shape[0]; A[:]=0; p=0; n=2
    for j in range(1,N):
        for i in range(j):
            A[i,j]=code[p]; A[j,i]=code[p]
            if code[p]>0 and j+1>n: n=j+1
            p+=1
    return n
# the root wire is not stored: terminals are the points 0 and 1 and count as joined.

@njit
def children(par,N,maxpend,cap):
    A=np.zeros((N,N),np.int64); L=par.shape[1]
    res=np.zeros((cap,L),np.uint8); k=0; made=0
    for h in range(par.shape[0]):
        n=unpack(par[h],A)
        for j in range(1,min(n+1,N)):
            for i in range(j):
                A[i,j]+=1;A[j,i]+=1
                nn=max(n,j+1); pend=0
                for v in range(2,nn):
                    s=0
                    for u in range(nn): s+=A[v,u]
                    if s<2: pend+=1
                made+=1
                if pend<=maxpend:
                    if k>=cap: return res[:0],-1
                    canon(A,nn,res[k]); k+=1
                A[i,j]-=1;A[j,i]-=1
    return res[:k],made

@njit
def potentials(A,n):
    """fraction-free Gauss-Jordan in whole numbers: point 1 at 0, unit current into point 0; returns det, det*potential"""
    m=n-1
    B=np.zeros((m,m+1),np.int64)
    idx=np.empty(m,np.int64); idx[0]=0
    for v in range(1,m): idx[v]=v+1
    for a in range(m):
        s=0
        for u in range(n): s+=A[idx[a],u]
        for b in range(m): B[a,b]=-A[idx[a],idx[b]]
        B[a,a]=s
    B[0,m]=1
    prev=1
    for c in range(m):
        if B[c,c]==0: return 0,np.zeros(n,np.int64)   # singular: principal minor of a grounded Laplacian is 0 only if not all joined
        pv=B[c,c]
        for r in range(m):
            if r==c: continue
            f=B[r,c]
            for q in range(m+1):
                B[r,q]=(B[r,q]*pv-f*B[c,q])//prev
        prev=pv
    x=np.zeros(n,np.int64)
    for a in range(m): x[idx[a]]=B[a,m]
    return prev,x

@njit
def connected_without(A,n,z):
    """all points but z hang together, with the root wire 0-1"""
    seen=np.zeros(n,np.bool_); st=np.empty(n*n+1,np.int64)
    s=0 if z!=0 else 1
    st[0]=s;t=1;seen[s]=True;c=1
    while t>0:
        t-=1;v=st[t]
        for u in range(n):
            if u!=z and not seen[u] and (A[v,u]>0 or v+u==1): seen[u]=True;c+=1;st[t]=u;t+=1
    return c==(n if z<0 else n-1)

@njit
def judge(codes,N):
    K=codes.shape[0]
    way=np.zeros(K,np.bool_);cur=np.zeros(K,np.bool_);rev=np.zeros(K,np.bool_);aut=np.zeros(K,np.int64);pts=np.zeros(K,np.int64)
    A=np.zeros((N,N),np.int64);tmp=np.zeros(codes.shape[1],np.uint8)
    for h in range(K):
        n=unpack(codes[h],A);pts[h]=n
        aut[h]=canon(A,n,tmp)
        w=True
        if n>2:
            for z in range(n):
                if not connected_without(A,n,z): w=False;break
        way[h]=w
        d,x=potentials(A,n)
        if d==0: continue
        ok=True
        for j in range(n):
            for i in range(j):
                if A[i,j]>0 and x[i]==x[j]: ok=False
        cur[h]=ok
        if not ok: continue
        for j in range(n):
            for i in range(j):
                if A[i,j]>0 and not rev[h]:
                    A[i,j]-=1;A[j,i]-=1
                    d2,y=potentials(A,n)
                    if d2!=0:
                        for b in range(n):
                            for a in range(b):
                                if A[a,b]>0 and (x[a]-x[b])*(y[a]-y[b])<0: rev[h]=True
                    A[i,j]+=1;A[j,i]+=1
    return way,cur,rev,aut,pts

def uniq(a):
    v=np.ascontiguousarray(a).view(np.dtype((np.void,a.shape[1])))
    _,i=np.unique(v[:,0],return_index=True)
    return a[i]

# ---- labelled blocks (2-connected simple graphs) from the block equation  log-free: x C'(x) = x exp(B'(x C'(x)))
def blocks(NN,Q):
    # polynomials in y (wires) as lists up to degree Q; c[n] = labelled connected graphs on n points
    def mul(a,b):
        r=[Fraction(0)]*(Q+1)
        for i,u in enumerate(a):
            if u:
                for j,w in enumerate(b[:Q+1-i]):
                    if w: r[i+j]+=u*w
        return r
    add=lambda a,b:[p+q for p,q in zip(a,b)]; sc=lambda a,s:[p*s for p in a]
    g=[[Fraction(comb(n*(n-1)//2,q)) for q in range(Q+1)] for n in range(NN+1)]
    c=[None]*(NN+1)
    for n in range(1,NN+1):
        s=g[n][:]
        for k in range(1,n): s=add(s,sc(mul(c[k],g[n-k]),-comb(n-1,k-1)))
        c[n]=s
    zero=[Fraction(0)]*(Q+1); one=[Fraction(1)]+[Fraction(0)]*Q
    D=NN                      # power series in x up to x^(NN-1)
    R=[zero]+[sc(c[n],Fraction(1,factorial(n-1))) for n in range(1,NN+1)]   # R = x C'
    E=[R[n+1] for n in range(D)]                                            # C' = exp(B'(R))
    lg=[zero]*D                                                             # log C'
    for n in range(1,D):
        s=sc(E[n],n)
        for k in range(1,n): s=add(s,sc(mul(lg[k],E[n-k]),-k))
        lg[n]=sc(s,Fraction(1,n))
    P=[None,R[:D]]                                                          # powers of R
    def smul(a,b):
        r=[zero]*D
        for i in range(D):
            if any(a[i]):
                for j in range(D-i):
                    if any(b[j]): r[i+j]=add(r[i+j],mul(a[i],b[j]))
        return r
    for k in range(2,D): P.append(smul(P[-1],P[1]))
    out={}; rest=lg[:]
    for k in range(1,D):      # B' = sum beta_k x^k, R^k starts with x^k
        beta=rest[k]
        for n in range(k,D): rest[n]=add(rest[n],sc(mul(beta,P[k][n]),-1))
        out[k+1]=[v*factorial(k) for v in beta]
    return out
kept_lst={}
print('compiled/loaded',flush=True)
lev=np.zeros((1,L),np.uint8)       # 0 wires: only the root wire
for m in range(1,M+1):
    maxp=2*(M-m); cap=3500000
    while True:
        ch,made=children(lev,N,maxp,cap)
        if made>=0: break
        cap*=4
    lev=uniq(ch)
    A=np.zeros((N,N),np.int64)
    way,cur,rev,aut,pts=judge(lev,N)
    assert not (cur&~way).any()
    # drawings on m+1 numbered points, terminals fixed
    dr=lambda sel: sum(2*factorial(m-1)//factorial(m-1-(int(p)-2))*1/1 if False else Fraction(2*factorial(m-1),factorial(m-1-(int(p)-2))*int(a)) for p,a in zip(pts[sel],aut[sel]))
    # blocks: sum over n labelled, unordered terminals:  list side n!/|Aut| ; formula side sum_q b(n,q) q C(m,q-1)
    lst={};
    for p,a in zip(pts[way],aut[way]): lst[int(p)]=lst.get(int(p),0)+Fraction(factorial(int(p)),int(a))
    kept_lst[m]=lst
    np.save(f'shapes_{M}_{m}.npy',lev[cur])
    s=f'{m} wires: kept rooted multigraphs {len(lev)} (children canonised {len(ch)}) | every wire on a way {int(way.sum())} | CURRENT IN EVERY WIRE {int(cur.sum())} | with a reversal {int(rev.sum())} | drawings of the latter on {m+1} numbered points {dr(cur)} | drawings of the way-list {sum(lst.values())} | cpu {time.process_time()-t0:.0f} s'
    print(s,flush=True); open('report.md','a').write(f'- run M={M}: '+s+'\n')

b=blocks(N,M+1)
print('labelled 2-connected simple graphs on 3,4,5,6 points:',[int(sum(b[n])) for n in (3,4,5) if n in b],flush=True)

for m,lst in kept_lst.items():
    frm={n:sum(b[n][q]*q*comb(m,q-1) for q in range(1,m+2)) for n in b if n<=m+1}
    frm={n:v for n,v in frm.items() if v}
    s=f'{m} wires: drawings of the way-list {sum(lst.values())}, by the block formula {sum(frm.values())}, equal for every number of points: {lst==frm} | cpu {time.process_time()-t0:.0f} s'
    print(s,flush=True); open('report.md','a').write(f'- run M={M}: '+s+'\n')
