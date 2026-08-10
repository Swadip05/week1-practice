# Movie Ticket Booking Summary
custmore_name = input("Enter customer name: ")
age = int(input("Enter age: "))
num_of_tickets = int(input("Enter number of tickets:"))

if age < 12:
    ticket_price = 120
elif age <= 50:
    ticket_price = 200
else:
    ticket_price = 150        

total_before_discount = ticket_price * num_of_tickets

if num_of_tickets > 5:
    discount = total_before_discount * 0.10
else:
    discount = 0

final_amount = total_before_discount - discount

print("Custmore name:", custmore_name)
print("Age:", age)
print("Number of tickets:", num_of_tickets)
print("Total before discount:", total_before_discount)
print("Discount:", discount)
print("Final amount:", final_amount)