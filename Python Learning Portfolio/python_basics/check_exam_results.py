maths=int(input('Enter your marks in Maths:'))
physics=int(input('Enter your marks in Physics:'))
chemistry=int(input('Enter your marks in Chemistry:'))
if maths>=33 and physics>=33 and chemistry>=33:
    print('Congratulations! You have passed in exams')
elif maths<33 and physics>=33 and chemistry>=33:
    print('You have failed in Maths')
elif maths>=33 and physics<33 and chemistry>=33:
    print('You have failed in Physics')
elif maths<33 and physics<33 and chemistry<33:
    print('You have failed in all three subjects')
elif maths>100 or physics>100 or chemistry>100:
    print('Please enter valid marks')
else:
    print('You have failed in Chemistry')
per=(maths+physics+chemistry)/300*100
print('Your percentage is:',per)
