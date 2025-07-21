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

#[syiua]
#s="dkqjcbctfqwudwppafgukip"
s="aaaaabbbzyx"

def top5order(s):
    s=sorted(s)
    uniq=[]
    for i in range(len(s)):
        if not any(s[i] in uniq for uniq in uniq):
            uniq.append([s[i],s.count(s[i])])
    uniq=sorted(uniq, key=lambda x: -x[1])
    us=""
    
    for i in range(5):
        us=us+uniq[i][0]
    return us



for i in range(len(rooms)):
    print(rooms[0],rooms[1],rooms[2],top5order(rooms[2]))

c=0



#301 - too low