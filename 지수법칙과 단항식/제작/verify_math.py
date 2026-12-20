from sympy import *
from fractions import Fraction
a,b,x=symbols('a b x', real=True,nonzero=True)
def chain(*vs):
 for u,v in zip(vs,vs[1:]):assert simplify(u-v)==0,(u,v)
for m in range(1,9):
 for n in range(1,9):
  chain(a**m*a**n,a**(m+n));chain((a**m)**n,a**(m*n))
  chain(a**m/a**n,a**(m-n),a**(m-n) if m>n else 1 if m==n else 1/a**(n-m))
 chain((a*b)**m,a**m*b**m);chain((a/b)**m,a**m/b**m)
chain(a**3/a**5,a**(-2),1/a**2)
chain(Rational(2**3,2**5),Rational(1,4))
chain(a**2/a**6,1/a**4)
chain((2*x)**4,16*x**4);chain((x/3)**2,x**2/9)
chain(3*a*2*b,6*a*b)
chain(-4*a**2*3*a*b,-12*a**3*b)
chain(6*a**2*b/(3*a),6*a**2*b*(1/(3*a)),2*a*b)
chain(12*a*b/(-3*a/2),12*a*b*(-2/(3*a)),-8*b)
chain((-3*a)**3*2*b/(3*a*b),-27*a**3*2*b*1/(3*a*b),-18*a**2)
chain(9*a/(6*a*b)*2*b**2,9*a*1/(6*a*b)*2*b**2,3*b)
chain((4*a)**2/a**2/a**2*2,(4*a)**2/(a**2)**2*2,16*a**2/a**4*2,32/a**2)
for k in [2,3,4]:
 side=Fraction(4)*k/k/k
 assert side**2*2==Fraction(32,k*k)
assert 2**2*2==8==4**2/2
print('Verified. Division conditions a != 0, b != 0 as applicable. Photo scale a > 1, evaluated at a=2.')
