# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# lst[2] = "hello"
# print(lst[2])











# lst2 = ["hello", "how are you", "hi", "weather", "sunny", "raining"]
# print(lst[5:3])
# for i in lst2:
#    print(i)

# hobby = input("What is your hobby?")
# dct = {"name":"amogh", "age":12, "sport":"soccer", "hobby":hobby}
# name = dct["name"]
# print(dct["age"])
# dct["age"] = 90
# print(f"my name is {dct["name"]}, my age is {dct["age"]}, I like {dct["sport"]} and my hobby is {dct["hobby"]}")

# # print(dct["age"])
# pony = "horse"
# print(pony[0])









# import random
# number = random.randint(0,50)
# wrong = 0
# flag = True
# while flag:
#     guess = int(input("guess a number: \n"))
#     if number > guess:
#         if abs(number - guess) <= 10:
#             print("number is too low, you are <= ten away")
#         else:
#             print("number is too low, you are more than ten away from the number")
#         wrong += 1
#     elif number < guess:
#         if abs(number - guess) <= 10:
#             print("number is too high, you are >= ten away")
#         else:
#             print("number is too high, you are more than ten away from the number")
#         wrong += 1
#     else:
#         print("you guessed the number")
#         print(f"you got {wrong} incorrect guesses")
#         flag = False

import random
secret = random.randint(1, 50)
def check_guess(b:int)->str:
    if b > secret:
        return "your guess is too high"
    elif b < secret: 
        return "your guess is too low"
    else: 
        return "your guess was correct!"

def getguess():
    guess = int(input("Choose a number from 1 - 50\n"))
    return guess

def play():
    wrong = 0
    flag = True
    while flag:
        num = getguess()
        x = check_guess(num)
        if x == "your guess was correct!":
            print(x)
            flag = False
        elif x == "your guess is too high":
            print(x)
            wrong += 1
        else:
            print(x)
            wrong += 1
    print(f"you got {wrong} guesses incorrect")
play()



