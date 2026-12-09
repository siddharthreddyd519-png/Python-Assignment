def factorial(n):
    result=1
    for i in range(1,n+1):
        result=result*i
    return result

def strong_num(num):
    res=0
    original=num
    while num>0:
        d=num%10
        add=factorial(d)
        res=res + add
        num=num//10
    return res==original
print(strong_num(145))
print(strong_num(1))
