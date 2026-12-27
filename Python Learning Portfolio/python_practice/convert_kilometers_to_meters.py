num=input('Enter Value in Km:')
try:
    num2=float(num)
    num3=num2*1000
    print(num3,'m')
except:
    print('Invalid Number')