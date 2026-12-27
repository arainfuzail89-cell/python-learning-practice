import random

while True:
    user=input('Do you want to roll the dice? (y/n):').lower()
    res= random.randint(1,6)
    res2= random.randint(1,6)
    if user == 'y':
        print(f'{res},{res2}')
    elif user== 'n':
        print('Thank you for playing')
        break
    else:
        print('Invalid Response')
