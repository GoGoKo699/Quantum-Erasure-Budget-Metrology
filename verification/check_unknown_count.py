"""Trace out bit strings directly, then integrate the canonical phase readout."""
import numpy as np
from math import comb,sqrt,pi
n=8
u=np.array([max(0,n/4-abs(j-n/2)) for j in range(n+1)])
u/=np.linalg.norm(u)
psi=np.array([u[x.bit_count()]/sqrt(comb(n,x.bit_count())) for x in range(2**n)])
phi=2*pi*(np.arange(1024)+.137)/1024
for t in range(n+1):
    s=n-t
    # Every column corresponds to an erased bit string.
    a=psi.reshape(2**s,2**t)
    r=a@a.T
    d=np.array([[int(x.bit_count()==h)/sqrt(comb(s,h)) for h in range(s+1)]
                for x in range(2**s)])
    rho=d.T@r@d
    wave=np.exp(1j*np.outer(phi,np.arange(s+1)))
    p=np.einsum('ij,jk,ik->i',wave.conj(),rho,wave).real
    deriv=2*np.einsum('ij,jk,ik->i',wave.conj(),rho,1j*wave*np.arange(s+1)).real
    risk=np.mean((2-2*np.cos(phi))*p)
    fisher=np.mean(deriv**2/p)
    e=np.array([[sqrt(comb(j,k)*comb(n-j,t-k)/comb(n,t)) for k in range(t+1)]
                for j in range(n+1)])
    formula=np.sum(np.diff(np.r_[0,u,0])**2)+np.dot(u[1:]*u[:-1],np.sum(np.diff(e,axis=0)**2,axis=1))
    assert abs(risk-formula)<1e-11
    assert (1-risk/2)**2<=risk*fisher+1e-10
    if s:
        assert 0<fisher<=n**2/(1+sqrt(t*(n-1)/s))**2+1e-10
    print(t,round(risk,9),round(fisher,9))
