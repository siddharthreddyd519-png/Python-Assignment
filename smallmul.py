x=1
while True:
    found=True
    for i in range(1,11):
        if x%i!=0:
            found=False
            break
    if found==True :
     break
    else:
       x=x+1
print(x)

            

