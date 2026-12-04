from random import randint
def easy_game_gess():
    count = 1
    adad = randint(1, 50)
    while True:
        gess = int(input(f"Enter a gess number(1,50)\n talash bare {count} ast: "))
        if gess > 50 or gess < 1:
            print("adad ra dar mahdode 1 ta 50 vared konid: ")
            continue
        if adad == gess:
            print(f"shoma ba bare {count} bordid")
            break
        elif adad > gess:
            print("adad bozorgtar ast")
        else:
            print("adad kochektar ast")
        if count == 10:
            print(f"shoma ba bare {count} bakhtid\n{adad} adad sistem ast")
            break
        count += 1

def normal_game_gess():
    count = 1
    adad = randint(1, 100)
    while True:
        gess = int(input(f"Enter a gess number(1,100)\n talash bare {count} ast: "))
        if gess > 100 or gess < 1:
            print("adad ra dar mahdode 1 ta 100 vared konid: ")
            continue
        if adad == gess:
            print(f"shoma ba bare {count} bordid")
            break
        elif adad > gess:
            print("adad bozorgtar ast")
        else:
            print("adad kochektar ast")
        if count == 7:
            print(f"shoma ba bare {count} bakhtid\n{adad} adad sistem ast")
            break
        count += 1

def hard_game_gess():
    count = 1
    adad = randint(1, 500)
    while True:
        gess = int(input(f"Enter a gess number(1,500)\n talash bare {count} ast: "))
        if gess > 500 or gess < 1:
            print("adad ra dar mahdode 1 ta 500 vared konid: ")
            continue
        if adad == gess:
            print(f"shoma ba bare {count} bordid")
            break
        elif adad > gess:
            print("adad bozorgtar ast")
        else:
            print("adad kochektar ast")
        if count == 3:
            print(f"shoma ba bare {count} bakhtid\n{adad} adad sistem ast")
            break
        count += 1
exit = "exit".lower()
first_time = True
while True:
    if first_time:
        gess_number_game = input("1. EASY GAME\n2. NORMAL GAME\n3. HARD GAME\n: ")
        if gess_number_game == "1":
            easy_game_gess()
        if gess_number_game == "2":
            normal_game_gess()
        if gess_number_game == "3":
            hard_game_gess()
        first_time = False
    else:
        gess_number_game = input("1. EASY GAME\n2. NORMAL GAME\n3. HARD GAME\n 4. EXIT: ")
        if gess_number_game == "1":
            easy_game_gess()
        if gess_number_game == "2":
            normal_game_gess()
        if gess_number_game == "3":
            hard_game_gess()
        if gess_number_game == "4":
            print("Good bye")
            break
