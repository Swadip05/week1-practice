n = int(input("Enter the number: "))

even_count = 0  
odd_count = 0

for i in range(1 , 11):
    result = n * i
    if result % 2 == 0:
        status = "even"
        even_count += 1
    else:
        status = "odd"
        odd_count += 1

    print(f"{n} * {i} = {result} - {status}")

print("Total even numbers:", even_count)
print("Total odd numbers:", odd_count)