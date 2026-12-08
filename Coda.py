number = int(input("Enter a number : "))

for multiplier in range(1, 11):
     result = number * multiplier
     print(f"{number} x {multiplier} = {result}")



number = int(input("Enter a number: "))

for multiplier in range(1, 11):
    for count in range(1, 2):
        result = number * multiplier
        print(f"{number} x {multiplier} = {result}")


number = int(input("Enter a number: "))

for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")
