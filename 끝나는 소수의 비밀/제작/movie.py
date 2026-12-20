from last import *
class Movie(Last):
 def render(self,t):
  self.init(t)
  for i,method in [(0,'fair'),(7,'ratio'),(10,'rational'),(14,'family'),(16,'decimals'),(22,'patterns'),(29,'notation'),(38,'move'),(40,'power'),(47,'pairs'),(52,'divide'),(60,'back'),(62,'minus'),(79,'rule'),(86,'direct'),(92,'plus'),(96,'relate'),(100,'orange'),(107,'grape'),(111,'reverse'),(115,'remains'),(118,'endnote')]:
   if t>=at(i,-.13):which=method
   else:break
  getattr(self,which)()
  self.players()
  return self.out()
if __name__=='__main__':
 import time
 b=time.time();s=Movie()
 for j in range(90):s.render(j*.29)
 print((time.time()-b)/90)
