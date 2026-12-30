"""Direct one-loss mixed-state QFI and global cost, using NumPy."""
import numpy as np

def test(n, order):
    x=np.arange(n+1)/n
    f=x*(1-x)*abs(2*x-1)**order
    f=f/np.linalg.norm(f)
    B=np.column_stack((f[:-1]*np.sqrt(1-x[:-1]),f[1:]*np.sqrt(x[1:])))
    rho=B@B.T
    assert abs(np.trace(rho)-1)<1e-11
    eig,U=np.linalg.eigh(rho)
    eig=np.maximum(eig,0)
    G=U.T@(x[:-1,None]*U)
    gap=eig[:,None]-eig
    den=eig[:,None]+eig
    qfi=np.sum(2*gap**2*G**2/np.maximum(den,1e-14))
    risk=2-2*np.trace(rho,offset=1)
    return 4*qfi,n*n*risk

for n in [48,96,192,384]:
    ratio,scaled=test(n,2.5)
    print(n,ratio,scaled)
    assert 0<ratio<1+1e-9 and scaled<100
assert ratio>.998
assert test(384,0)[0]<.8
