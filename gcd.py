a=48
b=60
i=1
gcd=1
while i<=min(a,b):
    if a%i==0 and b%i==0:
        gcd=i
    i=i+1
print(gcd)
