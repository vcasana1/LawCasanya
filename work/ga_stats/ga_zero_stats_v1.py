# Spacing statistics of the zeros of G and A (Castor-Pollux) and their position relative to the zeta zeros.
# Input: zeros_G.txt, cut_G_A_zeta/zeros_G_200_300_v1.txt, zeros_A.txt from vcasana1/PaperMath, branch castor-pollux-I, castor_pollux_I/
import numpy as np, mpmath as mp, sys
B=sys.argv[1] if len(sys.argv)>1 else './'
ld=lambda f: np.array([[float(x) for x in l.split()[:2]] for l in open(B+f) if l.strip() and not l.startswith('#')])
G=np.vstack([ld('zeros_G.txt'),ld('cut_G_A_zeta/zeros_G_200_300_v1.txt')]); A=ld('zeros_A.txt')
def rr(x):
    s=np.diff(np.sort(x)); r=np.minimum(s[1:],s[:-1])/np.maximum(s[1:],s[:-1]); return r.mean(), r.std()/np.sqrt(len(r))
gi=G[:,1]; ar=A[A[:,0]>2,0]
zz=np.array([float(mp.zetazero(k).imag) for k in range(1,139)]); zz=zz[zz<=300]
print('G zeros',len(G),'Im range %.2f %.2f'%(gi.min(),gi.max()),'Re min/mean/max/std %.3f %.3f %.3f %.3f'%(G[:,0].min(),G[:,0].mean(),G[:,0].max(),G[:,0].std()))
print('zeta zeros <=300:',len(zz))
print('<r> Im(G): %.3f +- %.3f'%rr(gi)); print('<r> zeta : %.3f +- %.3f'%rr(zz)); print('<r> A    : %.4f +- %.4f'%rr(ar))
print('refs: Poisson 0.386, GOE 0.531, GUE 0.600, lattice 1')
sa=np.diff(ar); print('A spacings: min %.5f max %.5f std %.5f'%(sa.min(),sa.max(),sa.std()))
for T in (100,200,300): print(T,'N_G',(gi<=T).sum(),'N_zeta',(zz<=T).sum())
d=np.array([np.min(np.abs(zz-g)) for g in gi]); ms=np.mean(np.diff(zz)); print('mean |ImG - nearest gamma| / mean gap: %.3f (uniform would be 0.25)'%(d.mean()/ms))
c=np.histogram(gi,bins=zz)[0]; print('G zeros per zeta gap: 0,1,2,3+ =',[int((c==k).sum()) for k in (0,1,2)],int((c>=3).sum()),'of',len(c),'gaps')
