largest_so_far=-1
print('before=',largest_so_far)
for the_num in [3,6,41,9,74,10]:
    if the_num>largest_so_far:
        largest_so_far=the_num
        print(largest_so_far,the_num)
print("after=",largest_so_far)