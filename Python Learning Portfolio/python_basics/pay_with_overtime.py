hrs=input("Enter Hours:")
Hours=float(hrs)
r=input("Enter Rate:")
Rate=float(r)
if Hours<=40:
    print(Hours*Rate)
else:
    print(40*Rate+(Hours-40)*Rate*1.5)