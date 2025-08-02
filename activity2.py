lower = int(input("\nEnter a lower range: "))
upper = int(input("Enter an upper range: "))

print("\nPrime numbers between", lower, "and", upper, "are:\n")
count = 0

for num in range(lower, upper + 1):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            count += 1
            print(num)

print("\nThe number of Prime Numbers between", lower, "and", upper, f"is: {count}\n")
            
            