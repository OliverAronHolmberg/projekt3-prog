import random
from msvcrt import getwch
import time
from colors import bcolors
from gamefunctions import calculateChar, determineWinner, clearScreen, Rock, Paper, Scissors

# Deklarera lista med alla tangentbords keys som används.
keys = ["R", "P", "S", "1", "2", "3", "Q", "N"]

# Deklarerar variabler som används i spelet.
wins = 0
losses = 0
ties = 0
rounds = 0
running = True

# Main loopen i spelet
while running:

    # Börja med att rensa skärmen och berättar vad man spelar och vilka knappar man kan trycka på.
    clearScreen()
    print(f"{bcolors.CYAN}=========================================")
    print(f"{bcolors.BOLD}{bcolors.CYAN}         ROCK, PAPER, SCISSORS           ")
    print(f"{bcolors.DEFAULT}{bcolors.CYAN}=========================================")
    print(f"{bcolors.DEFAULT}Press [R/1] for Rock, [P/2] for Paper, [S/3] for Scissors")
    print("Press [N] New Game, [Q] to Quit")

    # Berättar hur många rundor man spelat och hur många gånger man vunnit, förlorat och fått oavgjort.
    print(f"{bcolors.CYAN}=========================================")
    print(f"\n{bcolors.BLUE}Rounds {rounds} | Human Wins {wins} | AI wins {losses} | Ties {ties}")
    print(f"{bcolors.CYAN}=========================================")
    print(f"{bcolors.DEFAULT}\nYour choice: ", end="", flush=True)

    # Tar in knapptrycket med getwch och gör det till stora bokstäver.
    key = getwch().upper()

    # Ifall knapptrycket är i listan med knapptryck
    if key in keys:
        # Ifall man trycker Q avslutas spelet
        if key == "Q":
            print(f"{key}\n\n{bcolors.YELLOW}Thank you for playing!{bcolors.DEFAULT}")
            break
        # Ifall man trycker N återställs spelet
        elif key == "N":
            losses = 0
            wins = 0
            ties = 0
            rounds = 0
        else:
            # Annars måste man tryckt på de andra knapparna i listan.
            print(f"{bcolors.DEFAULT}{key}")
            # Räkna ut vilket alternativ man tryckt på med funktionen
            humanString = calculateChar(key)
            
            # AI väljer ett random nummer mellan 1-3, sedan väljer programmet vilket alternativ med funktionen
            aiNum = random.randint(1, 3)
            aiString = calculateChar(str(aiNum))

            # Snyggt sätt att räkna ner tills slutet
            print("\nRock...")
            time.sleep(0.6)
            print("Paper...")
            time.sleep(0.6)
            print("Scissors...")
            time.sleep(0.6)
            print("Shoot...\n")
            time.sleep(0.4)
            
            clearScreen()
            
            # Visar AI alternativ och spelar alternativ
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
            
            # Resultatet sammanställs och man lägger till 1 mer runda.
            result = determineWinner(humanString, aiString)
            rounds += 1
            
            # Printar ut text som säger ifall man vann eller inte
            if result == "Win":
                wins += 1
                print(f"{bcolors.GREEN}{bcolors.BOLD}!! YOU WON !!")
            elif result == "Loss":
                losses += 1
                print(f"{bcolors.RED}{bcolors.BOLD}!! YOU LOST !!")
            else:
                ties += 1
                print(f"{bcolors.YELLOW}{bcolors.BOLD}!! IT'S A TIE !!")
                
            # Tiden räknas ner till nästa runda.
            time.sleep(2.5)