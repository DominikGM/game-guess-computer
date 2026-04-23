## 🔥 Zaczynamy projekt „Komputer zgaduje Twoją liczbę”



play = "y"
while play == "y":


#Collors 
    yellow = "\033[33m"
    red = "\033[31m"
    blue = "\033[34m"
    green = "\033[32m"
    reset = "\033[0m"

    low = 1 
    high = 100
    c = "Correct"

    game = print(yellow + "==============================" + reset)
    print(red   + "      GAME GUESS COMPUTER     " + reset)
    print(yellow + "==============================" + reset)
    

    while True: 
        guess = (low + high) // 2
        print(yellow + f"I'm guessing:   {guess}" + reset)
        feedback = input(
            red + "(h) High" + reset + 
            blue + " (l) To low" + reset +
            green + "(c) Correct: " + reset)
        if feedback == "h" :
            high = guess - 1
        elif feedback == "l":
            low = guess + 1
            
        else:
            print("\nEnd of the game")
            break
    play = input("Play again? (y/n): ")
    
            