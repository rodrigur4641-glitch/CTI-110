# Ruth Rodriguez
# December 4, 2026
# Final Project
# This program is a simple text-based game that allows users to work a gift wrapping shop during the holiday season. 

import random 
import time

# list of moods, customers, papers, and ribbons 
MOODS = ["Sleepy 😴", "Calm ☺️", "Cheerful 😄", "Cozy 🥰"]
CUSTOMERS = ["Grandma Rosie 👵", "Milo 🧒", "Mr. Pine 🧔", "Celina 👧🏼", "Elias 👦", "Joshua 👨‍🦱", "Mauris 👩‍🦱", "Ruth 👱‍♀️"]
PAPERS = ["snowflake", "floral", "starry"]
RIBBONS = ["red", "gold", "blue"]

# Added an intro message with a pause function to create the feeling of a game.
def pause(message):
    print(message)
    time.sleep(2)

# Asks your nme and builds the character dictionary
def create_player():
    name = input("What is your name? ")
    player = {
        "name": name,
        "level": 1,
        "coins": 10,
        "happiness": 0,
        "gifts_wrapped": 0,
        "mood": MOODS[0],
        "last_customer": ""
    }
    # Return sends the player dictionary back to the main function so it can be used in the game.
    return player

# Changes the mood based on how much happiness you have
def update_mood(player):
    if player["happiness"] >= 8:
        player["mood"] = MOODS[3]       # cozy
    elif player["happiness"] >= 5:
        player["mood"] = MOODS[2]        # cheerful
    elif player["happiness"] >= 2:
        player["mood"] = MOODS[1]        # calm
    else:
        player["mood"] = MOODS[0]        # sleepy

# Shows your character's info and inventory
def show_status(player,inventory):
    print("💫🎀🎄🎁✨💫🎀🎄🎁✨")
    print(f"🧝 {player['name']}     Level: {player['level']}    💰 Coins: {player['coins']}")
    print(f"💖 Happiness: {player['happiness']}     🎁 Gifts Wrapped: {player['gifts_wrapped']}")
    print(f"📜 Paper: {inventory['paper']}      🎀 Ribbon: {inventory['ribbon']}")
    print(f"✨ Mood: {player['mood']}")
    print("💫🎀🎄🎁✨💫🎀🎄🎁✨")

# Shows a numbered menu and returns what you picked
def choose(question, options):
    print(question)
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")
    answer = input("> ")
    while answer not in [str(n) for n in range(1, len(options) + 1)]:
        answer = input("Please type one of the numbers: ")
    return options[int(answer) - 1]

# A customer asks for a paper, you pick one, and you get paid
def serve_customer(player, inventory):
    if inventory["paper"] > 0:
        customer = random.choice(CUSTOMERS)
        while customer == player["last_customer"]:
            customer = random.choice(CUSTOMERS)
        player["last_customer"] = customer
        wanted_paper = random.choice(PAPERS)
        pause(customer + " wants " + wanted_paper + " paper.")
        
        paper = choose("Which paper?", PAPERS)

        inventory["paper"] = inventory["paper"] - 1
        inventory["ribbon"] = inventory["ribbon"] - 1
        player["gifts_wrapped"] = player["gifts_wrapped"] + 1
        player["level"] = player["level"] + 1

        if paper == wanted_paper:
            pause("It's perfect! ✨ You earn 5 coins.")
            player["coins"] = player["coins"] + 5
            player["happiness"] = player["happiness"] + 2
        else:
            pause("Not quite! 🙂 You earn 1 coin.")
            player["coins"] = player["coins"] + 1
    else:
        pause("You're out of supplies! 🛒")

# Spends 5 coins on supplies 
def buy_supplies(player, inventory):
    if player["coins"] >= 5:
        player["coins"] = player["coins"] - 5
        inventory["paper"] = inventory["paper"] + 3
        inventory["ribbon"] = inventory["ribbon"] + 3
        pause("You bought 3 paper and 3 ribbons! 🛒")
    elif inventory["paper"] == 0:
        inventory["paper"] = 1
        inventory["ribbon"] = 1
        # Added a mouse to ensure that if the player doesn't have supplies that the user doesn't get stuck 
        pause("A shop mouse brings you free supplies! 🐭")
    else:
        pause("You need 5 coins.")

# Runs the game
def main():
    pause("🎄 Welcome to The Wrapping Nook! 🎄")
    pause("Make customers happy to win.")
    player = create_player()
    inventory = {"paper": 3, "ribbon": 3}

    # Game loop: the game will repeat until the player reached 10 happiness or the player closes the game
    while player["happiness"] < 10:
        update_mood(player)
        show_status(player, inventory)
        action = choose("What would you like to do?",
                        ["Help a customer", "Buy supplies", "Close shop"])
        if action == "Help a customer":
            serve_customer(player, inventory)
        elif action == "Buy supplies":
            buy_supplies(player, inventory)
        else:
            break

    # game ends 
    if player["happiness"] >= 10:
        pause("🏆 You win! Your shop is the coziest in town!")
    else:
        pause("🌙 Shop closed. Sleep well!")

# Start the game 
main()