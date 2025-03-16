import os
import sys

os.system('cls')

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day01-input.txt','r')
lines=f.readlines()
f.close()

rows=[]

for line in lines:
    rows.append(line.strip().split())

print(rows[0])

col1=[]
col2=[]

for i in range(len(rows)):
    col1.append(int(rows[i][0]))
    col2.append(int(rows[i][1]))

col1o=col1.copy()
col2o=col2.copy()



col1.sort()
col2.sort()

dst=0

for i in range(len(rows)):
    dst=dst+abs(col1[i]-col2[i])

print(dst)
    
#--part2--
simscore=0

for i in range(len(col1o)):
    print(f'{col1o[i]} - {col2o.count(col1o[i])}')
    
    simscore=simscore+(col2o.count(col1o[i])*col1o[i])

print(simscore)