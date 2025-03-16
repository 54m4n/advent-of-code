import os
import sys

#os.system('cls') #if it is win
os.system('clear') #if it is mac

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day05-input.txt')
input=f.read().split()
f.close()

order=[]
report=[]
for i in range(len(input)):
    if len(input[i])==5:
        order.append(str(input[i]).split('|'))
    else:
        report.append(str(input[i]).split(','))
    
        
print(order[0])
print(report[0])