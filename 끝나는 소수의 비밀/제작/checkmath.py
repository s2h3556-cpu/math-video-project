from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'.agents/skills/lecture-math-check/scripts'))
import check
from fractions import Fraction as Q
identities=[
 '-2=-2/1','1/4=0.25=0.25000','1/3=3/9','0.23=23/100=23/10^2=23/(2^2*5^2)',
 '0.123=123/1000=123/10^3=123/(2^3*5^3)','0.3=3/10=3/(2*5)',
 '20=2*2*5','20*5=(2*5)*(2*5)=10^2=100',
 '1/6=1/10+6/90','10=1*6+4','40=6*6+4',
 '21/60=(21/3)/(60/3)=7/20=7/(2^2*5)=(7*5)/(20*5)=35/100=0.35',
 '0.35*60=21','6/28=(6/2)/(28/2)=3/14=3/(2*7)=2/10+142857/9999990',
 '0.214*28=5.992','6-5.992=0.008=8/1000','235/999+5=5230/999'
]
def repeat(a,b):
 r=a%b;seen={}; digits=''
 while r and r not in seen:
  seen[r]=len(digits)
  n,r=divmod(r*10,b)
  digits+=str(n)
 j=seen.get(r,len(digits))
 return digits[:j],digits[j:]
count=0
for line in identities:
 terms=line.split('=')
 for a,b in zip(terms,terms[1:]):
  assert check.compare(a,b)['verdict']=='PASS',(a,b)
  count+=1
for a,b,answer in [(6,28,('2','142857')),(21,60,('35','')),(1,6,('1','6')),(1,3,('','3')),(21,99,('','21')),(246,999,('','246')),(5230,999,('','235')),(4,9,('','4')),(43,99,('','43')),(47,90,('5','2')),(23,99,('','23')),(1223,990,('2','35')),(2,9,('','2')),(5,9,('','5'))]:
 assert b>0 and repeat(a,b)==answer
 print(a,b,answer)
for left,right in [('10*x-x=4','9*x=4'),('9*x=4','x=4/9'),('100*x-x=43','99*x=43'),('99*x=43','x=43/99'),('100*x-10*x=52-5','90*x=47'),('90*x=47','x=47/90'),('(52-5)/(100-10)','47/90'),('23/99','(23-0)/(100-1)'),('(1235-12)/990','1223/990'),('2/9+3/9','5/9'),('(2142857-2)/9999990','2142855/9999990'),('2142855/9999990','3/14'),('9999990/714285','14'),('2142855/714285','3')]:
 assert check.compare(left,right)['verdict']=='PASS',(left,right)
 count+=1
print(count,'identities verified')
