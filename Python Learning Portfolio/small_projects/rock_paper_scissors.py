import random
choices = ('r','p','s')

while True:
    computer = random.choice(choices)
    user=input('Rock,paper or scissors? (r/p/s): ')
    
    if user not in choices:
        print('Invalid choice')
            
    elif user == computer:
        print(f'Tie!!, computer chose {computer}')     
    elif user == 'r' and computer == 'p':
        print(f'WELL DONE!! computer chose 📃 , you won!!')
    elif user == 'p' and computer == 'r':
        print(f'computer chose 🪨, You loose')
    elif user == 'r' and computer == 's':
        print(f'WELL DONE!! computer chose ✂️ , you won!!')
    elif user == 'p' and computer == 's':
        print(f'computer chose ✂️, You loose')
    elif user == 's' and computer == 'p':
        print(f'WELL DONE!! computer chose 📃 , you won!!')
    elif user == 's' and computer == 'r':
        print(f'computer chose 🪨, You loose')
        break
    user2=input('Do you want to continue? (y/n):')
    if user2 == 'y':
        continue
    elif user2 == 'n':
        quit()