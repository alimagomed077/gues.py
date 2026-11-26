import random

secret_number = random.randint(1, 10)
attemprts = 0
while True:
    user_input = input("Угадай число  от 1 до 10: ")

    if user_input.isdigit():
            guess = int(user_input)
            attemprts = attemprts + 1

            if guess == secret_number:    
                print(f"Поздравляю, ты угадал за {attemprts} попыток!")
                break
            elif guess > secret_number:
                print("Мое число меньше.")
            else:
                print("Мое число больше.")

else:
    print("Ошибка! нужно вести цифру, а не букву.")         
            
