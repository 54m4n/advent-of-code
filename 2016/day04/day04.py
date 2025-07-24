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

s="fkqbokxqflkxiyflexwxoalrppzxsbkdboerkqabsbilmjbkq" #bkxlq


def top5order(s):
    uniq=[]
    for i in range(len(s)):
        if not any(s[i] in uniq for uniq in uniq):
            uniq.append([s[i],s.count(s[i])])
    uniq=sorted(uniq, key=lambda x: -x[1])
    del(uniq[5:len(uniq)])
    
    for i in range(len(uniq)):
        print(uniq[i][0],uniq[i][1],ord(uniq[i][0]))
 
    us=""    
    for i in range(5):
        us=us+uniq[i][0]
    return uniq

order=top5order(s)



total=[]
j=0

while j!=4:
    maxord=int(ord(order[j][0]))
    maxsrsz=int(order[j][1])    
    print('-----------------')
    for i in range(len(order)-1):
        print(f'-> {i,maxord,maxsrsz,ord(order[i][0]),order[i][1],order}')
        if order[i][1]==maxsrsz and int(ord(order[i][0]))<maxord:            
            total.insert(j,order[i][0])
            del order[i]
    j=j+1




print(total)