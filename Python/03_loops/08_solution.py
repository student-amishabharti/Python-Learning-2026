# prime number: a number which is divisible only by 1 and itself

number = 8
is_prime = True
if number > 1:
    for i in range(2, number):
        if (number % i) == 0:
            is_prime = False
            break

print("is prime:", is_prime)