import os
import sys

os.system('cls')
path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day01-input.txt')
input=f.read().split()
f.close()

gyak=[]
for num in input:
    gyak.append((input.count(num), num))

gyak.sort(reverse=True)

val=[]
for db, num in gyak:
    if num not in val:
        val.append(num)
    if len(val)==3:
        break
print(f'3 legyaxibb szam: {val}')

c=1
for i in range(len(val)):
    c=c*int(val[i])
print(c)

#----- part2 ------
print("----- part2 ------")
c=1
gyak.sort()
print(f'3 legritkabb szam:')
for db, num in gyak[:3]:
    c=c*int(num)

print(c)