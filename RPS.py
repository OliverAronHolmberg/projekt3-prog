import random
from msvcrt import getwch
import os
import time
from colors import bcolors

keys = ["R", "P", "S", "1", "2", "3", "Q", "N"]
wins = 0
losses = 0
ties = 0
rounds = 0
running = True

Rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
      ROCK
"""

Paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
      PAPER
"""

Scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
    SCISSORS
"""

def calculateChar(char):
    if char == "R" or char == "1":
        return "Rock"
    elif char == "P" or char == "2":
        return "Paper"
    elif char == "S" or char == "3":
        return "Scissors"
    else:
        return None

def determineWinner(humanString, aiString):
    if humanString == aiString:
        return "Tie"
    elif humanString == "Rock" and aiString == "Scissors":
        return "Win"
    elif humanString == "Paper" and aiString == "Rock":
        return "Win"
    elif humanString == "Scissors" and aiString == "Paper":
        return "Win"
    else:
        return "Loss"

def clearScreen():
    os.system("cls")

while running:
    clearScreen()
    print(f"{bcolors.CYAN}=========================================")
    print(f"{bcolors.BOLD}{bcolors.CYAN}         ROCK, PAPER, SCISSORS           ")
    print(f"{bcolors.DEFAULT}{bcolors.CYAN}=========================================")
    print(f"{bcolors.DEFAULT}Press [R/1] for Rock, [P/2] for Paper, [S/3] for Scissors")
    print("Press [N] New Game, [Q] to Quit")
    print(f"{bcolors.CYAN}=========================================")
    print(f"\n{bcolors.BLUE}Rounds {rounds} | Human Wins {wins} | AI wins {losses} | Ties {ties}")
    print(f"{bcolors.CYAN}=========================================")
    print(f"{bcolors.DEFAULT}\nYour choice: ", end="", flush=True)

    key = getwch().upper()

    if key in keys:
        if key == "Q":
            print(f"{key}\n\n{bcolors.YELLOW}Thank you for playing!{bcolors.DEFAULT}")
            break
        elif key == "N":
            losses = 0
            wins = 0
            ties = 0
            rounds = 0
        else:
            print(f"{bcolors.DEFAULT}{key}")
            humanString = calculateChar(key)
            
            aiNum = random.randint(1, 3)
            if aiNum == 1:
                aiString = "Rock"
            elif aiNum == 2:
                aiString = "Paper"
            elif aiNum == 3:
                aiString = "Scissors"
            
            print("\nRock...")
            time.sleep(0.6)
            print("Paper...")
            time.sleep(0.6)
            print("Scissors...")
            time.sleep(0.6)
            print("Shoot...\n")
            time.sleep(0.4)
            
            clearScreen()
            print(f"{bcolors.CYAN}=========================================")
            print(f"{bcolors.RED}AI: ")
            
            if aiString == "Rock":
                print(Rock)
            elif aiString == "Paper":
                print(Paper)
            elif aiString == "Scissors":
                print(Scissors)
                
            print(f"{bcolors.YELLOW}                  VS")       
            
            if humanString == "Rock":
                print(Rock)
            elif humanString == "Paper":
                print(Paper)
            elif humanString == "Scissors":
                print(Scissors)
                
            print(f"{bcolors.GREEN}You:")
            print(f"{bcolors.CYAN}=========================================")
            print("\n")
            
            result = determineWinner(humanString, aiString)
            rounds += 1
            
            if result == "Win":
                wins += 1
                print(f"{bcolors.GREEN}{bcolors.BOLD}!! YOU WON !!")
            elif result == "Loss":
                losses += 1
                print(f"{bcolors.RED}{bcolors.BOLD}!! YOU LOST !!")
            else:
                ties += 1
                print(f"{bcolors.YELLOW}{bcolors.BOLD}!! IT'S A TIE !!")
                
            print(bcolors.DEFAULT, end="")
            time.sleep(2.5)