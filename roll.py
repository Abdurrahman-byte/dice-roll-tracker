import random
import json

ROLL_DICE = "dice.json"

def load_data():
    try:
        with open(ROLL_DICE, "r") as file:
            return json.load(file)
    except FileNotFoundError:    
     return 0

def save_data(dice_roll):
    with open(ROLL_DICE, "w") as file:
        json.dump(dice_roll, file, indent=4)


def roll_dice():
    roll_count = 0

    while True:
        print("\n--- Roll Dice ---")
        print("1. Roll Dice")
        print("2. Load Data")
        print("3. Save Data")
        print("4. Quit")

        choice = input("Choose option(1-4): ")


        if choice == "1":
           result = random.randint(1, 6)
           roll_count += 1
           print(f"You rolled a: {result}")
           print(f"Total Rolls: {roll_count}")
        elif choice == "2":
            roll_count = load_data()
            print(f"Data loaded! Total: {roll_count}")
        elif choice == "3":
            save_data(roll_count)
            print("Roll data saved successfully!")
        elif choice == "4":
            print(f"Total rolls: {roll_count}")
            print("Quitting program.. Goodbye!")
            break
        else:
            print(f"Total rolls: {roll_count} ")
            print("Invalid choice!")

if __name__== "__main__":
    roll_dice()            

