customer_name = input("Enter your name: ")
name_1  = input("Enter the name of the first product: ")
price_1 = int(input("Enter the price of the first product: "))
name_2  = input("Enter the name of the first product: ")
price_2 = int(input("Enter the price of the first product: "))
name_3  = input("Enter the name of the first product:  ")
price_3 = int(input("Enter the price of the first product: "))
total_amount = price_1 + price_2 + price_3
discount = 0
if total_amount > 3000:
              discount = 0.1 * total_amount
final_amount = total_amount - discount
print(f"Customer name -> {customer_name}")
print("Product details")
print(f" {name_1} : {price_1}")
print(f" {name_2} : {price_2}")
print(f" {name_3} : {price_3}")
print(f" Total amount is {total_amount}")
print(f" Discount is {discount}")
print(f"Final amount to be paid is {final_amount}")
