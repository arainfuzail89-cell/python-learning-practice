import random

computer= random.randint(1,100)
guess=0

while True:
    try:
        user=int(input('Guess a number: '))
    except ValueError:
        print('Error!!!!,Enter a Valid Number!')
        continue
    guess=guess+1
    if user < computer:
        print('Too Low, Guess higher number!')
    elif user> computer:
        print('Too high, Guess lower number!')
    else:
        print(f'Correct, your guess was {computer}, You Took {guess} attempts')
        break
