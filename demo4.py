start = int(input("Enter the first interval:"))
end = int(input("Enter the second interval:"))
for i in range(start, end + 1):
    if n > 1:
        is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
        if is_prime:
            print(n, end ="")