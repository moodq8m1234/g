all_games = []

print("\n\t1.to enter\n\t2.to print all list\n\t3.to print a specific game\n\t4.to Exit")
while True:
    user_input1 = int(input("\nenter num(1-2-3-4): "))
    if user_input1 == 1 :
        n = input("game: ") 
        r = float(input("your rate from 10 : "))
        game  ={"Name": n ,"rate" :r}
        all_games.append(game)
    elif user_input1 == 2:
            if len(all_games)== 0:
                print("empyt list .try enter your game")
            else:
                for i in all_games:
                    print(i)
    elif user_input1 == 3:
        if len(all_games)== 0:
            print("empyt list .try enter your game")
        user_input2 = int(input(f"enter num (0-{len(all_games)-1}) :"))
        if user_input2 < len(all_games) and user_input2 >= 0 :
            print(all_games[user_input2])
        else:
            print ("wrong num!! try agein")
    elif user_input1 ==4:
        break
    else:
        print("wrong num!! . try agein")  