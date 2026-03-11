def collatz(number):
    if number % 2 == 0:
      value = number // 2
    else:
       value = 3 * number + 1
    print(value, end=" ")
    return value

number = int(input("Enter number: "))

while number != 1:
   number = collatz(number)
    

    

