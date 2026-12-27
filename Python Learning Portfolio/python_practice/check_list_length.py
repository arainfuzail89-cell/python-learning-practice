# n=[1,2,3,4,5,6]
# if len(n)>3:
#     print(f'length is too long({len(n)} , expected <= 3)')

if (n:= len([1,2,3,4,5,6])) > 3:
    print(f'Lenght is too long({n} elements, expected <= 3)')