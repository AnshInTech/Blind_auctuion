import os

def clear_screen():
    os.system('cls')

print("This is a blind auction program.\nThe higgest bidder will win the auction.")

game = True
while game:
    name = input("Enter your name :")
    amount = int(input("Enter your amount :$"))
    ask = input("Do there is a another bidder \n")
    if ask == "yes":
        game = True
        clear_screen()
    if ask == "no":
        game = False
        def winner(name_c , amount_c):
            d = {}
            d[name_c] = amount_c
            for keys in d:
                j = d[keys]
                highest = 0
                
                if j > highest:
                    highest = j

            print(f"the winner of this blind auction is {name_c} with amount of ${highest}")
        winner(name_c=name,amount_c=amount)