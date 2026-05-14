import math
import random

Pi = math.pi
Tau = math.pi * 2
Phi = (1+math.sqrt(5)) / 2
Euler = math.e
Numbers = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 99, Pi, Tau, Phi, Euler)
NewNumbers = []
NewNumberSymbols = []
NewNumber = 0


#startup and menu
def start():
    print("WELCOME TO THE CANTOR'S DIAGONAL PROOF SIMULATOR \n")
    print("MAIN MENU \n--------------------- \n [1] Run Simulation \n [2] Quit")
    MenuInput = input()
    if MenuInput == "1":
        Run()
    elif MenuInput == "2":
        QuitGame()
    else:
        start()


# reruns the run function
def RunAgain():
    Response = input("Would you like to run another simulation? (y/n): ")
    if (Response.lower() == "y" or Response.lower() == "yes"):
        NewNumbers.clear()
        NewNumberSymbols.clear()
        Run()
    elif (Response.lower() == "n" or Response.lower() == "no"):
        start()
    else:
        RunAgain()


# runs the program
def Run():
    print("CANTOR'S DIAGONAL PROOF SIMULATION")
    MathItUp()
    NN0 = f"{NewNumbers[0]}"
    NN1 = f"{NewNumbers[1]}"
    NN2 = f"{NewNumbers[2]}"
    NN3 = f"{NewNumbers[3]}"
    NN4 = f"{NewNumbers[4]}"
    NN5 = f"{NewNumbers[5]}"
    NN6 = f"{NewNumbers[6]}"
    NN7 = f"{NewNumbers[7]}"
    NN8 = f"{NewNumbers[8]}"
    NN9 = f"{NewNumbers[9]}"
    NewNumber = f"0.{NN0[2:3]}{NN1[3:4]}{NN2[4:5]}{NN3[5:6]}{NN4[6:7]}{NN5[7:8]}{NN6[8:9]}{NN7[9:10]}{NN8[10:11]}{NN9[11:12]}"


    print(f" 01. {NewNumberSymbols[0]} = {NN0[0:2]}*{NN0[2:3]}*{NN0[3:12]}")
    print(f" 02. {NewNumberSymbols[1]} = {NN1[0:3]}*{NN1[3:4]}*{NN1[4:12]}")
    print(f" 03. {NewNumberSymbols[2]} = {NN2[0:4]}*{NN2[4:5]}*{NN2[5:12]}")
    print(f" 04. {NewNumberSymbols[3]} = {NN3[0:5]}*{NN3[5:6]}*{NN3[6:12]}")
    print(f" 05. {NewNumberSymbols[4]} = {NN4[0:6]}*{NN4[6:7]}*{NN4[7:12]}")
    print(f" 06. {NewNumberSymbols[5]} = {NN5[0:7]}*{NN5[7:8]}*{NN5[8:12]}")
    print(f" 07. {NewNumberSymbols[6]} = {NN6[0:8]}*{NN6[8:9]}*{NN6[9:12]}")
    print(f" 08. {NewNumberSymbols[7]} = {NN7[0:9]}*{NN7[9:10]}*{NN7[10:12]}")
    print(f" 09. {NewNumberSymbols[8]} = {NN8[0:10]}*{NN8[10:11]}*{NN8[11:12]}")
    print(f" 10. {NewNumberSymbols[9]} = {NN9[0:11]}*{NN9[11:12]}* \n \n")
    print(f"NEW NUMBER GENERATED FROM DIAGONAL: {NewNumber} \n")
    print("THE NEW NUMBER GENERATED FROM THE DIAGONAL OF THE LIST OF IRRATIONAL NUMBERS ABOVE, DOES NOT MATCH ANY OF THE NUMBERS IN SUCH LIST. \n")
    print("PROOF RESULT: THERE ARE DIFFERENT SIZED INFINITIES \n")
    RunAgain()


#square roots and divides the numbers
def MathItUp():
    InBetween = random.sample(Numbers, k=10)
    for x in InBetween:
        Number = 0
        if  x >= 7 or  x == 2 or  x == 3 or  x == 5:
            if x > 10:
                NewNumberSymbols.append(f"SQ.RT OF {x} / 10")
            else:
                NewNumberSymbols.append(f"SQ.RT OF {x}  / 10")
            Number = math.sqrt(x)
            Number = Number/10
            NewNumbers.append(Number)
        else:
            if x == math.pi:
                NewNumberSymbols.append(f"Pi          / 10")
            if x == math.e:
                NewNumberSymbols.append(f"Euler       / 10")
            if x == math.pi * 2:
                NewNumberSymbols.append(f"Tau         / 10")
            if x == (1+math.sqrt(5)) / 2:
                NewNumberSymbols.append(f"Phi         / 10")
            Number = x/10
            NewNumbers.append(Number)




#quits the program
def QuitGame():
    print("Thank you for using the Cantor's Diagonal Proof Simulator. See you again soon!")
    quit()

start()







