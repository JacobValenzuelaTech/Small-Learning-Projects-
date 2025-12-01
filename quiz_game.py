print("Welcome to my computer quiz!")
print("participants must be 13+.")

while True:
    answer = input("enter your answer: ").strip()
    try:
        age = int(answer)
        if age >= 13:
            print("Welcome to my quiz!")
            break
        else:
            print("Sorry, you are too young!")
        continue
    except ValueError:
        print("Please enter a real number!")


while True:
    playing = input("Would you like to play? ").lower().strip()
    if playing in ["yes", "y", "yeah"]:
        break
    elif playing == ["no", "n", "nope"]:
        print("Thank you for playing!")
        exit()
    else:
        print("Sorry, I didn't understand that.")

print("Awesome! Let's begin!")



answer = input("what is your name? ")
if answer == "answer":
    print("Hello! " + answer)
else:
    print("Hello!, " + answer)

VALID_PIES = [
    # 🍎 FRUIT PIES
    "apple", "cherry", "blueberry", "peach", "pear", "apricot",
    "strawberry", "rhubarb", "blackberry", "raspberry", "boysenberry",
    "gooseberry", "elderberry", "loganberry", "marionberry", "huckleberry",
    "plum", "nectarine", "pineapple", "mango", "kiwi",

    # 🎃 CLASSIC PIES
    "pumpkin", "pecan", "sweet potato", "mincemeat", "chess", "shoofly",
    "boston cream", "whoopie", "derby",

    # 🍋 CITRUS PIES
    "key lime", "lemon meringue", "lime", "orange", "grapefruit",
    "tangerine",

    # 🍌 CREAM PIES
    "banana cream", "chocolate cream", "coconut cream", "vanilla cream",
    "strawberry cream", "peanut butter cream", "chocolate banana",

    # 🍫 CHOCOLATE PIES
    "chocolate", "chocolate silk", "mississippi mud", "german chocolate",
    "french silk", "grasshopper", "rocky road",

    # 🥥 TROPICAL PIES
    "coconut", "haupia", "ambrosia", "pineapple coconut", "mango coconut",

    # 🧀 CHEESECAKE PIES (Yes, they're pies!)
    "cheesecake", "new york cheesecake", "strawberry cheesecake",
    "chocolate cheesecake", "lemon cheesecake",

    # 🌰 NUT PIES
    "walnut", "almond", "peanut", "macadamia", "hazelnut", "pistachio",

    # 🍓 BERRY PIES
    "mixed berry", "triple berry", "strawberry rhubarb", "blueberry peach",

    # 🥧 REGIONAL/UNIQUE PIES
    "transylvanian", "vinegar", "transparent", "burnt sugar", "buttermilk",
    "hoosier sugar cream", "green tomato", "mock cherry", "impossible",
    "fried", "pot", "shepherds", "cottage", "leather", "scrapple",

    # 🍬 SPECIALTY PIES
    "snickers", "reeses", "twix", "oreo", "samoa", "kit kat",
    "salted caramel", "nutella", "smores", "red velvet",

    # 🌽 SAVORY PIES (Bonus!)
    "chicken pot", "shepherds", "meat", "tourtiere", "cornish", "steak",
    "seafood", "quiche", "spanakopita"
]
while True:
    pie = input("what is your favorite pie? ").lower().strip()
    if pie in VALID_PIES:
        print(f"{pie.title()}!, My favorite!")
        break
    else:
        print(f"{pie.title()}!, I didn't understand that.")

print("Thank you playing!")










