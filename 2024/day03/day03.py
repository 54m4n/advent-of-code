import os
import sys

#os.system('cls') #if it is win
os.system('clear') #if it is mac

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day03-input.txt')
text=f.read()
f.close()

#--part1 solution--
#190604937
#--part2 solution--
#82857512

text1=text.split('mul(')

def isint(n):
    return n.isdigit()

sum=0

for i in range(len(text1)):
    actrow=(text1[i].split(')')[0].split(','))
    if len(actrow)==2:
        if len(actrow[0])<4 and len(actrow[0])>0 and len(actrow[1])<4 and len(actrow[1])>0:
            if isint(actrow[0]) == True and isint(actrow[1])==True:
                sum=sum+int(actrow[0])*int(actrow[1])
print(sum)

#--part2--

text2=text.replace('\n','')
text2=text2.replace('do()','\ndo()')
text2=text2.replace("don't()","\ndon't()")
text2=text2.split('\n')

sum=0
newstr=""
for i in range(len(text2)):
    try:
        if (text2[i][:7:1])!="don't()":
            newstr=newstr+str(text2[i])
    except:
        pass        
    

text3=newstr.split('mul(')

for i in range(len(text3)):
    actrow=(text3[i].split(')')[0].split(','))
    
    if len(actrow)==2:
        if len(actrow[0])<4 and len(actrow[0])>0 and len(actrow[1])<4 and len(actrow[1])>0:
            if isint(actrow[0]) == True and isint(actrow[1])==True:
                sum=sum+int(actrow[0])*int(actrow[1])
    
print(sum)