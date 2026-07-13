# def boat(x:int) -> int:
#     # print(f"{x} is a number")
#     return str(x)

# num = boat(5)
# print(num)























# count = 10
# while count < 20:
#     print(count)
#     count += 1

# x = 24
# while x < 35:
#     print(x)
#     x += 2

# i = 24
# for x in range(6):
#     print(i)
#     i += 2



# for x in range(31, 36):
#     print(x)

# for i in range(36, 53, 4):
#     print(i)


# y = int(input("choose a number\n"))
# def square(num:int):
#     print(num*num)


# def multiply(num: int, num2: int)-> int:
#     ans = num*num2
#     print(ans)
#     return ans
# y = 5
# x = 6
# print(f"{x} multiplied by {y} is equal to {multiply(y, x)}")






















# def sub(num: int, num2: int)-> str:
#     return str(num-num2)
# x = 7
# y = 5
# print(f"{x} minus {y} is equal to {sub(x, y)}")




# def rand(num1: int, num2: int)-> float|int:
#     return num1/num2
# rand(3,2)
# print(rand(3,2))






# b = float(input("how much is your bill?\n"))
# y = int(input("how much do you want to tip?\n"))
# def tip(bill: float, t:int)-> float|int:
#     total_tip = bill*t/100
#     total = total_tip + bill
#     return total
# print(f"your total bill is {tip(b, y)}")


# def greet():
#     print("hello")
# for i in range(3):
#     greet()

# def greet2(name:str):
#     print(f"hello, {name}")
# greet2("amogh")


# def multiply(num:int , num2:int):
#     ans = num*num2
#     print(f"{num} multiplied by {num2} is equal to {ans}")
# multiply(5, 3)

# def power(num:int, num2:int):
#     ans = num**num2
#     print(ans)
# # numbers = power(5, 2)
# # v = power(9, 5)
# # print(numbers)
# # print(v)
# print(f"{power(2, 3)}")






















# def divide(num:int, num2:int):
#     ans = num/num2
#     return ans
# divide(10, 5)
# division = divide(10, 5)
# print(f"the division of 10 and 5 is {division}")








# def add(a, b):
#     print(a+b)
#     return a+b
# def multiply(x, y):
#     first = add(x, y)
#     print(first*first)    
# multiply(3, 4)






















# def sub(a, b):
#     print(a-b)
#     return a-b
# def square(x, y):
#     z = sub(x, y)
#     print(z**2)
# square(5, 2)






















# def greet():
#     print("hello")
# greet()
# def morning(name:str):
#     greet()
#     print(f"good morning {name}")
# morning("Jack")


# def night():
#     name = input("What is your name?\n")
#     print(f"good night {name}")
# night()





















import random
def comparison(b:int)->str:
    a = random.randint(0, 100)
    print(f"the number was {a}")
    if b > a:
        return "too high"
    elif b < a:
        return "too low"
    else:
        return "equal"
    
def ask():
    number = int(input("choose a number from 0 - 100\n"))
    guess = comparison(number)
    print(guess)
ask()