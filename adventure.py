"""A small choose-your-own-adventure game set in an enchanted forest."""


def ask_choice(prompt, choices):
    """Display numbered choices and return a valid choice number."""
    while True:
        print(prompt)
        for number, choice in enumerate(choices, start=1):
            print(f"{number}. {choice}")

        answer = input("Enter the number of your choice: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(choices):
            return int(answer)
        print(f"Please enter a number from 1 to {len(choices)}.\n")


def show_status(health, inventory):
    items = ", ".join(inventory) if inventory else "nothing"
    print(f"\nHealth: {health} | Inventory: {items}\n")


def main():
    print("Welcome to The Enchanted Forest!")
    name = input("What is your name, adventurer? ").strip() or "Adventurer"
    health = 3
    inventory = []

    print(
        f"\nHello, {name}. A silver mist curls around your feet as you enter "
        "the enchanted forest."
    )

    first_choice = ask_choice(
        "\nAt a fork in the forest, where will you go?",
        [
            "Follow the glowing mushrooms.",
            "Follow the river's song.",
            "Investigate the old hollow oak.",
        ],
    )
    if first_choice == 1:
        inventory.append("moonberry")
        print("\nYou find a ripe moonberry and tuck it safely away.")
    elif first_choice == 2:
        inventory.append("silver key")
        print("\nA silver key glints between the river stones. You pick it up.")
    else:
        health -= 1
        inventory.append("thorn charm")
        print(
            "\nA branch snaps back and scratches you, but inside the oak "
            "you find a protective thorn charm."
        )
    show_status(health, inventory)

    second_choice = ask_choice(
        "A little fox is trapped beneath a fallen branch. What do you do?",
        [
            "Lift the branch and free the fox.",
            "Search the nearby ruins.",
            "Rest beside a sparkling spring.",
        ],
    )
    if second_choice == 1:
        inventory.append("fox's favor")
        print(
            "\nYou free the fox. It thanks you and promises to remember "
            "your kindness."
        )
    elif second_choice == 2:
        if "silver key" not in inventory:
            inventory.append("silver key")
            print("\nAmong the ruins, you discover a silver key.")
        else:
            print("\nThe ruins are quiet, but you already have their key.")
    else:
        health = min(3, health + 1)
        print("\nThe spring restores your strength.")
    show_status(health, inventory)

    if health <= 0:
        print(f"{name}, you collapse before reaching the forest's heart. You lose.")
        return

    final_choice = ask_choice(
        "At the forest's heart, a thorn guardian blocks the way home. "
        "How will you get past?",
        [
            "Offer the guardian a moonberry.",
            "Unlock the ancient gate with the silver key.",
            "Face the guardian with your thorn charm.",
        ],
    )

    if final_choice == 1 and "moonberry" in inventory:
        print(
            "\nThe guardian savors the moonberry and steps aside. "
            f"You leave the forest safely, {name}. You win!"
        )
    elif final_choice == 2 and "silver key" in inventory:
        print(
            "\nThe silver key turns in the ancient lock. The gate opens, "
            f"and you escape the forest, {name}. You win!"
        )
    elif final_choice == 3 and "thorn charm" in inventory and health >= 2:
        print(
            "\nYour thorn charm glows and shields you from the guardian. "
            f"You find the path home, {name}. You win!"
        )
    else:
        print(
            "\nThe guardian's magic overwhelms you, and the forest closes "
            f"around you, {name}. You lose!"
        )


if __name__ == "__main__":
    main()
