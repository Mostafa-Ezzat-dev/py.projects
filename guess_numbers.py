import random

def guess_the_number():
    secret_num = random.randint(1,100)
    attempt = 0
    
    print("welcome to gussing numbers program which number will you choice")
    
    while True :
        try:
            guess = int(input("enter your guess " ))
            attempt += 1
            
            if guess < secret_num :
                print("the requiered num is greater than this")
            elif guess > secret_num :
                print("the requiered num is smaller than this")
            else:
                print(f"you entered the correct number \n {attempt} attempts in {secret_num} congreatulations")
                break
        except ValueError :
            print("please enter the correct number")
            
guess_the_number()