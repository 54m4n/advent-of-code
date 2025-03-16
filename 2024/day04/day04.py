import os
import sys

os.system('cls') #if it is win
#os.system('clear') #if it is mac

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day04-input.txt')
t=f.readlines()
f.close()

cols=len(t[0].strip())
rows=len(t)

xmastrix=[["" for _ in range(cols)] for _ in range(rows)]


for i in range(rows):
    for j in range(cols):        
        xmastrix[i][j]=t[i][j]



c=0

for i in range(rows):
    for j in range(cols):      
        if xmastrix[i][j]=="X":
            #lr
            word=""
            if j+3<=139:
                for k in range(1,4):                
                    try:
                        word=word+str(xmastrix[i][j+k])
                        if word=="MAS":
                            c=c+1
                    except:
                        word=""
            #rl
            word=""                
            if j-3>=0:
                for k in range(1,4):
                    try:                                        
                        word=word+str(xmastrix[i][j-k])                                                            
                        if word=="MAS":                        
                            c=c+1                        
                    except:
                        word=""

            #u
            word=""
            if i-3>=0:            
                for k in range(1,4):
                    try:
                        word=word+str(xmastrix[i-k][j])
                        if word=="MAS":
                            c=c+1
                    except:
                        word=""
            #d
            word=""
            if i+3<=139:            
                for k in range(1,4):
                    try:
                        word=word+str(xmastrix[i+k][j])
                        if word=="MAS":
                            c=c+1
                    except:
                        word=""
            #tl
            if i-3>=0 and j-3>=0:
                word=""
                for k in range(1,4):
                    try:
                        word=word+str(xmastrix[i-k][j-k])
                        if word=="MAS":
                            c=c+1
                    except:
                        word=""
            #tr
            if i-3>=0 and j+3<=139:
                word=""
                for k in range(1,4):
                    try:
                        word=word+str(xmastrix[i-k][j+k])
                        if word=="MAS":
                            c=c+1
                    except:
                        word=""
            #dl
            if i+3<=139 and j-3>=0:
                word=""
                for k in range(1,4):
                    try:
                        word=word+str(xmastrix[i+k][j-k])
                        if word=="MAS":
                            c=c+1
                    except:
                        word=""
            #dr
            if i+3<=139 and j+3<=139:
                word=""
                for k in range(1,4):
                    try:
                        word=word+str(xmastrix[i+k][j+k])
                        if word=="MAS":
                            c=c+1
                    except:
                        word=""
            
    
print(c)
c=0
#--part1 answer: 2575--

#--part2--

for i in range(1,rows-1):
    for j in range(1,cols-1):      
        if xmastrix[i][j]=="A":        
            #tl-to-dr
            word=str(xmastrix[i-1][j-1])+"A"+str(xmastrix[i+1][j+1])
            if word=="MAS" or word=="SAM":
                #tr-to-dl
                word2=str(xmastrix[i-1][j+1])+"A"+str(xmastrix[i+1][j-1])
        if (word=="MAS" or word=="SAM") and (word2=="MAS" or word2=="SAM"):            
            c=c+1
            word=""
            word2=""
print(c)
#5205   -   too high
#--part2 answer: 2041--