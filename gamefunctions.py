import os

# Deklarerar strings med Symboler för rock, paper och scissors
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

# Funktion som räknar ut vad man gjort för drag baserat på vad man tryckt på
def calculateChar(char):
    if char == "R" or char == "1":
        return "Rock"
    elif char == "P" or char == "2":
        return "Paper"
    elif char == "S" or char == "3":
        return "Scissors"
    else:
        return None

# Funktion som räknar ut vem som vunnit spelet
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
    
# Funktion som rensar skärmen
def clearScreen():
    os.system("cls")