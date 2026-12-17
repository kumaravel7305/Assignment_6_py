
#1. No Arguments and No Return Value
def odd_even():
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print(num, "is Even")
    else:
        print(num, "is Odd")

odd_even()


#2. Arguments and No Return Value
def odd_even(num):
    if num % 2 == 0:
        print(num, "is Even")
    else:
        print(num, "is Odd")

n = int(input("Enter a number: "))
odd_even(n)


#3. No Arguments and With Return Value
def odd_even():
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

result = odd_even()
print("The number is", result)


#4. Arguments and With Return Value
def odd_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

n = int(input("Enter a number: "))
result = odd_even(n)

print("The number is", result)
