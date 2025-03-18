import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day05-input.txt')

words=[]

for l in f:
    words.append(l.strip())
f.close()

vowels=['a','e','i','o','u']


s="asdkfjasf22jj2f"

print(s.count('a'))



#--1--
print('--1--')
t=0


for i in range(len(words)):
    vcount=0
    j=0
    while vcount<3 and j<len(words[i]):
        if words[i][j] in vowels:
            vcount=vcount+vowels.count(words[i][j])
        j=j+1
    
    


        
        

