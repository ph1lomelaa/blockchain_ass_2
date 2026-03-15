import random

def is_prime(n, k=128):
    """Test if a number is prime."""
    if n == 2 or n == 3:
        return True
    if n <= 1 or n % 2 == 0:
        return False
    s = 0
    d = n - 1
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(k):
        a = random.randint(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_bytes(size: int):
    numbers = []
    for _ in range(size):
        numbers.append(random.randint(0, 255))
    return bytes(numbers)

def generate_prime_candidate(length):
    """Generate an odd integer randomly."""
    p = random.getrandbits(length)
    p |= (1 << length - 1) | 1
    return p

def generate_prime_number(length=1024):
    """Generate a prime number of specified length."""
    p = 0
    while not is_prime(p, 128):
        p = generate_prime_candidate(length)
    return p
