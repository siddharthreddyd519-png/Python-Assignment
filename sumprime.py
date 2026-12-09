def is_prime(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i=i+1
    return True

def sum_of_primes(limit):
    total = 0

    for num in range(2, limit):
        if is_prime(num):
            total += num

    return total
print(sum_of_primes(100000))
   