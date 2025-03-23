import os
import platform
from hashlib import md5


if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')


gotit=False
i=0

while gotit!=True:
    secret="iwrupvqb"+str(i)
    acthash=(md5(secret.encode()).hexdigest())
    if acthash[0:6:1]=="000000": #part one: if acthash[0:6:1]=="00000": 
        gotit=True
        print(secret)
    i=i+1

    