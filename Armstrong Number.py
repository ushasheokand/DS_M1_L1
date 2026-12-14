# Armstrong Number Checker
print("===== ARMSTRONG NUMBER CHECKER =====")

# TODO 1: Ask for a number with input() and save it in number.
#         Keep it as text. Do not use int() here.
number = int(input("Enter a Number"))

# TODO 2: Count the digits.
#   2a: Save len(number) in digit_count.
#   2b: Print "Number of digits: " and the count, using an f-string.

length= len(str(number))
print(f"Number Of Digits: {length}")


# TODO 3: Loop through each digit in number.
#   3a: Make power = int(digit) ** digit_count
#   3b: Print "<digit> to the power <digit_count> = <power>"
#   3c: Add power to total using +=
total = 0
for i in str(number):
    power= int(i) ** length
    print(f" {i} to the power of {length} = {power}")
    total += power


# TODO 4: Show the result.
#   4a: Print "Sum of the powers = <total>"
#   4b: If total equals int(number), print "<number> is an Armstrong number."
#       Otherwise print "<number> is not an Armstrong number."

print(f" Sum Of the powers = {total} ")
if total == int(number):
    print(f" {number} is an Armstrong Number")
else:
    print(f"{number} is not an Armstrong Number")