import os
import sys

os.system('cls')

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day02-input.txt')
input=f.read()
f.close()

'''
for i in range(len(input)):
    print(input[i])
'''

print(input[0])