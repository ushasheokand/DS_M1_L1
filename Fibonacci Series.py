# Fibonacci Series of a number using recursion
def fibonacci(n: int) -> list[int]:
    if n <= 0:
        return []
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]

num = int(input("Enter number"))
print(fibonacci(num))  