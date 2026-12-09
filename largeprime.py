def prime(n):
    divis=2
    fact=[]
    while divis*divis<=n:
        if n%divis==0:
            n=n//divis
            fact.append(divis)
        else:
            divis=divis+1
    if n>1:
        fact.append(n)
    return fact

def large(fact):
    large=fact[0]
    for i in fact:
        if i>large:
            large=i
    return large
print(large(prime(13195)))

def length(fact):
    return len(fact)
print(length(prime(13195)))

def dist(n):
    unique=set(prime(n))
    return len(unique)

def consecutive():
    n=2
    while True:
        if dist(n)==4 and dist(n+1)==4 and dist(n+2)==4 and dist(n+3)==4:
            return n
        n=n+1
print(consecutive())
        