string = input("\nEnter your own word: ").lower()
char = input("Enter your own character: ").lower()

i = 0
count = 0

while (i < len(string)):
    if (string[i] == char):
        count += 1
    
    i += 1

print(f"\nThe total number of times '{char}' has occurred = {count}\n")