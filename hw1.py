n =int(input("enter a number")) 
numbers = []
for i in range(n) :
    num = int (input(":"))
    numbers.append(num)
if n > 1 :
    numbers[0],numbers[-1] = numbers[-1], numbers[0]

    
print(numbers)