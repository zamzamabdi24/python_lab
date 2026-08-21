def square(number):
    return number * number


def is_even(number):
    return number % 2 == 0


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


number = int(input("enter a number: "))

print("square:", square(number))

if is_even(number):
    print("the number is even")
else:
    print("the number is odd")

print("fahrenheit:", celsius_to_fahrenheit(number))