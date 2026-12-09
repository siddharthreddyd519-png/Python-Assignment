largest=0
for x in range(100,1000):
  for y in range(x,1000):
    z=x*y
    s=str(z)
    rev=s[::-1]
    if s==rev:
     if z>largest:
       largest=z
print(largest)

