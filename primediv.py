def primefact(num):
    div=2
    factors=[]
    while div*div<=num:
        if num%div==0:
            num=num//div
            factors.append(div)
        else:
             div=div+1  
    if num>1:
         factors.append(num) 
    return factors
print((primefact(97)))


