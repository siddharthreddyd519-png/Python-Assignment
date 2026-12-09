
def hcf2(a,b):
    while b!=0:
        a,b=b,a%b
    return a

def lcm(a,b):
    lcm2=a*b//hcf2(a,b)
    return lcm2
print(hcf2(0, 5))  
print(hcf2(12, 0)) 
print(lcm(0, 5))   
print(lcm(12, 18)) 