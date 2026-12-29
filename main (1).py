import random
import time
def Dice():
    Roll = random.randint(1, 6)
    print('You rolled', Roll)
    return Roll
LStart=[4, 9, 39, 44, 14]
LEnd=[26, 67, 62, 74, 55]
SHead=[22, 85, 34, 61, 99]
SEnd=[3, 7, 16, 49, 2]
A= 0
while A<=100:
    B= Dice()
    if A>100:
        print('You cannot move',B,'steps','You are still in cell',A)
        continue        
    print('You are in cell', A)
    if A==95:
        if B==6:
            print('The number is higher after adding the rolled number')
            A-=B    
    elif A==96:
        if B==6:
            print('The number is higher after adding the rolled number')
            A-=B
        elif B==5:
            print('The number is hugher after adding the rolled number')
            A-=B
    elif A==97:
        if B==6:
            print('The number is higher after adding the rolled number')
            A-=B
        elif B==5:
            print('The number is higher after adding the rolled number')
            A-=B
        elif B==4:
            print('The number is higher after adding the rolled number')
            A-=B
    elif A==98:
        if B==6:
            print('The number is higher after adding the rolled number')
            A-=B
        elif B==5:
            print('The number is higher after adding the rolled number')
            A-=B
        elif B==4:
            print('The number is higher after adding the rolled number')
            A-=B
        elif B==3:
            print('The number is higher after adding the rolled number')
            A-=B
    elif A==99:
        if B!=1:
            print('The number is higher after adding the rolled number')
            A-=B                                            
    A+=B
    time.sleep(0.5)
    if A== 4:
        A=26
        print('You stepped on the ladder, your new cell is',A)
    elif A==9:
        A=67
        print('You stepped on the ladder, your new cell is',A)
    elif A== 39:
        A= 62
        print('You stepped on the ladder, your new cell is',A)
    elif A==44:
        A=74
        print('You stepped on the ladder, your new cell is',A)
    elif A==14:
        A=55
        print('You stepped on the ladder, your new cell is',A)
    elif A==22:
        A=3
        print('You stepped on a snakes head, your new cell is',A)
    elif A==85:
        A=7
        print('You stepped on a snakes head, your new cell is',A)
    elif A==34:
        A=16
        print('You stepped on a snakes head, your new cell is',A)
    elif A==61:
        A=49
        print('You stepped on a snakes head, your new cell is',A)
    elif A==99:
        A=2
        print('You stepped on a shakes head, your new cell is',A)
if A== 100:
    print('You won')        