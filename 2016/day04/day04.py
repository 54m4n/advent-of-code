import os
import platform




if platform.system()=='Windows':
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)


#fubrjhqlf-edvnhw-dftxlvlwlrq-803[wjvzd]

f=open(f'{path}{os.sep}day04-input.txt')
rooms=[]
for l in f:
    s=l.strip().replace('-','')
    encs=s.split('[')[0]
    encs=encs[0:len(encs)-3:1]
    sectorid=s[len(s)-10:len(s)-7:1]
    checksum=s[len(s)-6:len(s)-1:1]
    rooms.append([encs,sectorid,checksum])
f.close()

#s="fkqbokxqflkxiyflexwxoalrppzxsbkdboerkqabsbilmjbkq" #bkxlq
s="aaaaabbbzyx" #abxyz


def top5order(s):
    uniq=[]
    for i in range(len(s)):
        if not any(s[i] in uniq for uniq in uniq):
            uniq.append([s[i],s.count(s[i])])
    uniq=sorted(uniq, key=lambda x: (-x[1], x[0]))
    del(uniq[5:len(uniq)])
    return uniq

c=0

nrooms=[]


for k in range(len(rooms)):
    order=top5order(rooms[k][0])
    top=[]
    topstr=""
    for j in range(5):
        maxchr=ord(order[0][0])
        maxord=order[0][1]
        for i in range(len(order)):
            if ord(order[i][0])<=maxchr and order[i][1]>=maxord:
                top=order[i]
                index=i
        del(order[index])        
        topstr=topstr+top[0]
        #print(order)
    if topstr==rooms[k][2]:
        nrooms.append([rooms[k][0],rooms[k][1]])
        c=c+int(rooms[k][1])
print(c)

#------------------------
#print(nrooms[0][0],nrooms[0][1])
alphabet=list("abcdefghijklmnopqrstuvwxyz")

s="a"
rot=10
print(alphabet)
print(alphabet.index(s))

