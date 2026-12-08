def greet_customer():
    print("Welcome to the student snack counter!")
    print("Fresh snacks, made just for you :) ")

greet_customer()

price_per_meal = float(input(" Enter price per meal in pounds: "))
meals_sold = int(input(" Enter number of meals sold: "))

def calculate_total(price, cups):
    total = price * cups
    return total

total_cost = calculate_total(price_per_meal, meals_sold)

rounded_total = round(total_cost, 2)  
print ("total cost", rounded_total)

def thanks_message(meals):
    if meals >= 5:
        print ("Thank you so much for your support!")
    else:
        print ("Thank you for stopping by our snack stand!")
print (thanks_message (meals_sold))