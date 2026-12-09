num=99
temp=num
x=0
while temp>0:
    x=x+1
    temp=temp//10
total=0
while num>0:
    d=num%10
    y=pow(d,x)
    total=total+y
    num=num//10
print(total)
