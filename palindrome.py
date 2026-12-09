num=int(input("enter num"))
reverse=""
original=num
while num>0:
    d=num%10
    reverse=reverse+str(d)
    num=num//10
print(reverse)
if reverse==original:
    print("palindrome",reverse)
else:
    print("not palindrome")