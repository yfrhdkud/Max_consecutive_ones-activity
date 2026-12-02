def max_ones(n):
    arr = [1]*n + [0] + [1]*n
    streak = best = 0
    for x in arr:
        if x: streak += 1
        else: streak = 0
        if streak > best: best = streak
    return best

n = int(input("Enter a number: "))
guess = input(f"What is the maximum ones in {n}?: ")
print(f"Max ones = {max_ones(n)}, your guess: {guess}")