x = 29
i = 2
is_prime = True

while i < x:
    if x % i == 0:
        is_prime = False
        break
    i = i + 1

if is_prime:
    print(x, "is a prime number")
else:
    print(x, "is not a prime number")