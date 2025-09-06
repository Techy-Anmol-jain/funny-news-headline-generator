import random

subjects = [
    "Sam Altman", "Elon Musk", "Sundar Pichai",
    "Jensen Huang", "Tim Cook", "Mark Zuckerberg", "Bill Gates"
]
actions = [
    "launches Product", "cancels", "dances with",
    "eats", "declares war on", "orders", "celebrates"
]
places = [
    "at Red Fort", "in Mumbai Local Train", "a plate of samosa",
    "inside Parliament", "at Ganga Ghat", "during IPL match", "at India Gate"
]

while True:
    headline = f"BREAKING NEWS: {random.choice(subjects)} {random.choice(actions)} {random.choice(places)}"
    print("\n" + headline)
    

    user_input = input("\nDo you want another headline? (Yes/No): ").strip().lower()
    if (user_input == "no"):
        break

print("\nThanks for using the fake headline generator. Have a good day ahead!")
