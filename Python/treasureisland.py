print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_  
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_  
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')

print("Treasure Island welcomes you")
print("Find the Treasure")

choice1 = input("You are at a crossroad. Where do you wana go? TYPE 'left' or 'right': ").lower()

if choice1 == "left":

    choice2 = input("You Arrive At A Lake. Type 'wait' to wait for a boat or 'swim' to swim accross: ").lower()

    if choice2 == "wait":

        choice3 = input("You At A House With 3 Doors. One Red, One Blue, And Yellow./n"
        "Which color do you choose? ").lower()

        if choice3 == "red":
            print("room full of Fire. You Loose!")

        elif choice3 == "blue":
            print("Room Full Of Beastes. You Loose!") 

        elif choice3 == "yellow":
            print("You Found The Treasure You Win. Congragulations!")

        else:
            print("You Choose A Door That Doesn't Exsist")

    else:
        print("You are Attacked By Angry Piranhas. You Loose!")

else:
    print("You Got Hit By A Train. You Loose")            

            


    


