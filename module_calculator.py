#if a number is divisible by 3, print fizz
#if a number is divisible by 5, print buzz 
# if a number is divisible by both, fizzbuzz

def module_calculator():


  user_input = int(input("Choose a number:  "))
  for number in range(1,user_input + 1):
    if number % 5 == 0 and number % 3 == 0:
        print(str(number) + " = fizzbuzz")
    elif number % 3 == 0:
        print(str(number) + " = fizz")
    elif number % 5 == 0:
        print(str(number) + " = buzz")

module_calculator()
