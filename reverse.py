num=12345
reverse=""
while num>0:
    d=num%10
    reverse=reverse+str(d)
    num=num//10
print(reverse)