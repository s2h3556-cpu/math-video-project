from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'.agents/skills/lecture-math-check/scripts'))
from check import pair,sp,X
x=X
y,a,b=sp.symbols('y a b',real=True)
def chain(*values):
 for v,w in zip(values,values[1:]):assert sp.cancel(v-w)==0,(v,w)
def test(*items,nonzero=False):
 rows=[pair(s) for s in items]
 for v,holes in rows:assert holes==sp.EmptySet or nonzero and holes==sp.FiniteSet(0)
 chain(*(v for v,h in rows))
 print('PASS',items[0],items[-1],'x != 0' if nonzero else '')
test('(2*x)^2','2^2*x^2','4*x^2')
test('(3+1)^2','16')
test('3+1^2','4')
test('(2*x)^2-2*(x+1)','4*x^2-(2*x+2)','4*x^2-2*x-2')
test('4*x^2-2*x-2+x+1','4*x^2-x-1','4*x^2-(x+1)')
chain((3*x+4*y)+(5*x-2*y),3*x+5*x+4*y-2*y,8*x+2*y)
chain((3*x+4*y)-(5*x-2*y),3*x-5*x+4*y+2*y,-2*x+6*y)
chain(5*x-(y-2*(4*x-(3*x-y))),5*x-(y-2*(4*x-3*x+y)),5*x-(y-2*(x+y)),5*x-(y-2*x-2*y),5*x-(-2*x-y),5*x+2*x+y,7*x+y)
chain((a+b)/2+(a-b)/3,(3*(a+b)+2*(a-b))/6,(3*a+3*b+2*a-2*b)/6,(5*a+b)/6)
test('44-8-8','36-8','28')
test('2*x*(3*x+2)','2*x*3*x+2*x*2','6*x^2+4*x')
test('(6*x^2+4*x)/(2*x)','(6*x^2+4*x)*(1/(2*x))','6*x^2/(2*x)+4*x/(2*x)','3*x+2',nonzero=True)
test('(2*x)^2-2*(x+1)+(6*x^2+4*x)/(2*x)','4*x^2-2*x-2+3*x+2','4*x^2+x',nonzero=True)
chain((4*x**2-2*y).subs(y,x+1),4*x**2-2*x-2)
for n in range(1,101):
 assert (2*n)**2>=2*(n+1) and (2*n)**2-2*(n+1)+(6*n*n+4*n)//(2*n)==4*n**2+n
test('4*3^2+3','28+11','39')
print('All checks passed')
