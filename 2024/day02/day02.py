import os

#os.system('clear') #if it is mac
os.system('cls') #if it is win

path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day02-input.txt')
lines=f.readlines()
f.close()

rows=[list(map(int, line.strip().split())) for line in lines]

def dif(input):
    errorlist=[]
    for i in range(len(input)-1):
        difference=abs(input[i]-input[i+1])
        if difference<1 or difference>3:
            errorlist.append(int(i))
    return errorlist if errorlist else True


def incdec(input):
    errorlist=[]
    for i in range(len(input)-2):
        if (input[i]<input[i+1]>input[i+2]) or (input[i]>input[i+1]<input[i+2]):
            errorlist.append(i+2)
    return errorlist if errorlist else True

c=0
c2=0

for row in rows:
    dif_result=dif(row)
    incdec_result=incdec(row)
    
    if dif_result==True and incdec_result==True:
        c+=1
        continue
        
    safe_after_removal=False
    for delindex in range(len(row)):
        modified_row=row[:delindex]+row[delindex+1:]
        if dif(modified_row)==True and incdec(modified_row)==True:
            safe_after_removal=True
            break
    
    if safe_after_removal:
        c2+=1

print(f'safe: {c}')
print(f'plus safe: {c2}')
print(f'all safe: {c+c2}')
