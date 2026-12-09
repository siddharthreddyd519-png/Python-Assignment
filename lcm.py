a=48
b=60
i=max(a,b)
while True:
    if i%a==0 and i%b==0:
        lcm=i
        break
    i=i+1
print(lcm)

def hcf(a,b):
    c=min(a,b)
    i=1
    high=1
    while i<=c:
        if a%i==0 and b%i==0:
            high=i
        i=i+1
    return high
result=hcf(12,14)
print(hcf(12, 18))  
print(hcf(20, 30))  
print(hcf(7, 13))   
print(hcf(100, 25)) 
print(hcf(1, 5))    
print(result)