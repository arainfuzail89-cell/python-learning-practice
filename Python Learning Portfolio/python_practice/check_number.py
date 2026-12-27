num=input('Enter a number')
try:
    num2=float(num)
    if num2<0:
        print('Negative Number')
    if num2>0:
        print('positive number')
    if num2%2==0:
        print('Even number')
    if num2%2==1:
        print('odd number')
except:
    print('Invalid Input')