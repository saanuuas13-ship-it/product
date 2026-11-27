
import sys
danuuu
def calculate_total(prices):
    return sum(prices)

products = ["Shoes", "Clothes", "Smartphone", "Smart Watch"]

prices = []

for product in products:
    price = float(input("Enter price of " + product + ": "))
    prices.append(price)

total = calculate_total(prices)

print("\n----- Purchase Receipt -----")

for i in range(len(products)):
    print(products[i], ":", prices[i])

print("Total Purchase Amount:", total)
