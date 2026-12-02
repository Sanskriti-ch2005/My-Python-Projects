import random
com = random.randint(1,100)
tries = 0

while True:
    tries = tries+1
    num = int(input("guess your number between 1-100"))

    if num == com:
        print(f"congratulations you have won in {tries} tries!")
    
        break
    
    elif num>com:
        print("sorry wrong guess go lower")

    elif num<com:
        print("sorry wrong guess go higher")