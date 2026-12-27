import random

computer = random.randint(1, 100)
guesses = 0

while True:
    try:
        user = int(input('Enter your guess (1-100): '))
    except ValueError:
        print('Please enter a valid number.')
        continue

    guesses += 1

    if user > computer:
        print('Too high, guess lower.')
    elif user < computer:
        print('Too low, guess higher.')
    else:
        print(f'Correct! The number was {computer}. You took {guesses} attempts.')
        break