# My first use of python integrated with a real life problem
print("Welcome to the Python Cafe!")
customer_name = input("Before we begin, What is your name? ")
print("Hello, " + customer_name + "! Now let's order some Coding coffee!")

# Prices
price_coffee = 3.50
price_latte = 4.00
price_capuccino = 3.00
price_espresso = 3.50
price_americano = 2.00
price_hotchocolate = 4.50
price_mocha = 5.00

# Menu
print("Coffee: $" + str(price_coffee))
print("Latte: $" + str(price_latte))
print("Capuccino: $" + str(price_capuccino))
print("Espresso: $" + str(price_espresso))
print("Americano: $" + str(price_americano))
print("Hot Choccy: $" + str(price_hotchocolate))
print("Mocha: $" + str(price_mocha))
menu_items = ["coffee", "latte", "capuccino", "espresso", "americano", "hot chocolate", "mocha"]
print("Our menu:", menu_items)

# Code itself
grand_total = 0
ordering = "yes"

while ordering == "yes":
    choice = input("What would you like to order? (coffee/latte/capuccino/espresso/americano/hot choccy/mocha): ").lower()

    if choice == "coffee":
        cost = price_coffee
    elif choice == "latte":
        cost = price_latte
    elif choice == "capuccino":
        cost = price_capuccino
    elif choice == "espresso":
        cost = price_espresso
    elif choice == "americano":
        cost = price_americano
    elif choice in ["hot choccy", "hot chocolate"]:
        cost = price_hotchocolate
    elif choice == "mocha":
        cost = price_mocha
    else:
        retry = input("Sorry, we don’t have that. Would you like to choose something else? (yes/no): ").lower()
        if retry == "no":
            print("No worries! Come back anytime, " + customer_name + "!")
        else:
            continue

    quantity = int(input("How many servings is that? "))

    total_cost = cost * quantity

    if quantity > 1:
        print("Congrats! You get $2 off for being so cool!")
        total_cost -= 2

    grand_total += total_cost

    ordering = input("Would you like to order anything else? (yes/no): ").lower()

# After loop ends (done ordering)
is_student = input("Are you a student? (yes/no): ").lower()
if is_student == "yes":
    print("Student discount applied, enjoy an additional 10% off!")
    grand_total *= 0.9
else:
    print("Too bad boomer")

print("Your total will come to: $" + str(round(grand_total, 2)))
print("Thank you, " + customer_name + "! Please come again.")

