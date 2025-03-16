import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day02-input.txt')

wrap=[]

for l in f:
    wrap.append([int(l.strip().split('x')[0]),int(l.strip().split('x')[1]),int(l.strip().split('x')[2])])

f.close()

#--1--
print('--1--')

sumwrap=0

for i in range(len(wrap)):
    l=wrap[i][0]
    w=wrap[i][1]
    h=wrap[i][2]
    if l>=w and l>=h:
        minarea=w*h
    if w>=l and w>=h:
        minarea=l*h
    if h>=w and h>=l:
        minarea=w*l
    sumwrap=sumwrap+(minarea)+(2*l*w)+(2*w*h)+(2*h*l)
    
print(sumwrap) 

#--2--
print('--2--')
sumribbon=0

for i in range(len(wrap)):
    l=wrap[i][0]
    w=wrap[i][1]
    h=wrap[i][2]
    if l>=w and l>=h:
        minribbon=w+w+h+h+(l*h*w)
    if w>=l and w>=h:
        minribbon=l+l+h+h+(l*h*w)
    if h>=w and h>=l:
        minribbon=w+w+l+l+(l*h*w)
    sumribbon=sumribbon+minribbon
    
print(sumribbon)
