largest=None
while True:
    number=input('Enter a Number or Type Done to finish:')
    if number=='Done' or number=='done':
        break
    try:
        num=float(number)
    except:
        print('Please Enter a Number')
        continue
    if largest is None:
        largest=num
    elif num>largest:
        largest=num
if largest is None:
    print("You didn't enter any number")
else:
    print('The largest number is:',largest)