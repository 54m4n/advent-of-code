import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day02-input.txt')

rows=[]

for l in f:
    rows.append(l)

f.close()

keypad=[[1,2,3],[4,5,6],[7,8,9]]

for i in range(3):
    for j in range(3):
        print(keypad[i][j],end=' ')
    print()

print('----------------')

x=1
y=1
code=""
for i in range(len(rows)):
    actstr=str(rows[i]).replace("['","").replace("']","")    
    for j in range(len(actstr)):
        if actstr[j]=='U' and x!=0:
            x=x-1
        if actstr[j]=='D' and x!=2:
            x=x+1
        if actstr[j]=='L' and y!=0:
            y=y-1
        if actstr[j]=='R' and y!=2:
            y=y+1
    code=code+str(keypad[x][y])
print(code)

print('----------------')

#part 2

keypad=[[0,0,1,0,0],[0,2,3,4,0],[5,6,7,8,9],[0,'A','B','C',0],[0,0,'D',0,0]]

for i in range(5):
    for j in range(5):
        print(keypad[i][j],end=' ')
    print()


x=0
y=2
code=""
for i in range(len(rows)):
    actstr=str(rows[i]).replace("['","").replace("']","")    
    for j in range(len(actstr)):
        if actstr[j]=='U' and x!=0:
            x=x-1
            if keypad[x][y]==0:
                x=x+1
        if actstr[j]=='D' and x!=4:            
            x=x+1
            if keypad[x][y]==0:
                x=x-1
        if actstr[j]=='L' and y!=0:
            y=y-1
            if keypad[x][y]==0:
                y=y+1
        if actstr[j]=='R' and y!=4:
            y=y+1
            if keypad[x][y]==0:
                y=y-1
    code=code+str(keypad[x][y])

print(code)



print('----------------')
