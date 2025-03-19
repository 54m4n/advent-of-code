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



#--1--
print('--1--')
t=0

isok=0

for i in range(len(words)):
    nice=False
    vowelcount=0
    doublecount=False
    noletters=False
    actword=words[i]
    for j in range(len(actword)):
        if j<len(actword)-1:
            if actword[j]==actword[j+1]:
                doublecount=True
        vowelcount=vowelcount+vowels.count(actword[j])

    if 'ab' not in actword and 'cd' not in actword and 'pq' not in actword and 'xy' not in actword:
        noletters=True

    if vowelcount>=3 and doublecount==True and noletters==True:
        isok=isok+1
    
print(isok)


#--2--
print('--2--')

words=['qjhvhtzxzqqjkmpb']

for i in range(len(words)):
    for j in range(len(words[i])-1):
        doubletter=words[i][j:j+2:1]        
        if words[i].count(doubletter)>=2:
            print(f'{doubletter} ok')