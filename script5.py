import math
def area_of_circle(pi, radius):
    area = pi * radius * radius
    return area
def total_due(money, tax_rate):
    total = money + (money * tax_rate)
    return total
def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * (5/9)
    return celsius
pi = math.pi
radius = float(input("Enter the radius of the circle: "))
print("Area of circle:", round(area_of_circle(pi, radius), 2))
money = float(input("Enter the amount of money: "))
tax_rate = float(input("Enter the tax rate) : "))
print("Total due:", round(total_due(money, tax_rate), 2))
fahrenheit = float(input("Enter temperature in Fahrenheit: "))
print("Temperature in Celsius:", round(fahrenheit_to_celsius(fahrenheit), 5))