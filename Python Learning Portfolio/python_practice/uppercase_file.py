fname=input('ENTER FILE NAME')
fh=open(fname)
for lx in fh:
    print(lx.upper().rstrip())