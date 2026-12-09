primes=[]
num=2
while True:
  start=2
  is_prime=True
  while start<=num**0.5:
     if num%start==0:
      is_prime=False
      break
     start=start+1
  if is_prime==True:
    primes.append(num)
  num=num+1
  if len(primes)==10001:
    print(primes[10000])
    break
