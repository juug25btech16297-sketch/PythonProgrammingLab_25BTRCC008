def digit_sum(number):
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)

number = 5824
print("Sum of digits:", digit_sum(number))
print("Sum of digits of 7:", digit_sum(7))
print("Sum of digits of 0:", digit_sum(0))
