password=input('Enter Password')
if len(password)<8:
    print('Invalid:Password must contain atleast 8 characters')
else:
    has_number=False
    has_letter=False
    for character in password:
        if character.isalpha():
            has_letter=True
        elif character.isdigit():
            has_number=True
    if has_letter==True and has_number==True:
        print('Password is Valid and secure!')
    elif has_letter==False:
        print('Invald:Password must contain atleast one letter')
    elif has_number==False:
        print('Invalid:Password must contain atleast one number')