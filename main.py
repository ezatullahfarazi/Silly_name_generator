from random import choice


funny_first_names = [
    "Pickle",
    "Banana",
    "Waffles",
    "Snickle",
    "Bubbles",
    "Zigzag",
    "Nugget",
    "Fizzy",
    "Tofu",
    "Chonky",
]
funny_last_names = [
    "McGiggles",
    "VonMeow",
    "Snortlepop",
    "Boogerstein",
    "Wigglepants",
    "Sparklebrain",
    "Fluffernugget",
    "Blunderwitz",
    "Bubblewrap",
    "Tickletush",
]


def silly_name_generator(fnames: list, lnames: list) -> str:
    """Getting two lists of first and last name, returns a combination of them."""
    while True:
        random_name = choice(fnames)
        random_last = choice(lnames)
        print("\n\n")
        print(f"{random_name} {random_last}\n")
        print("\n\n")
        response = input("Press Enter to continue else n to terminate the program.")
        if response.lower() == "n":
            break
    input("\n Press Enter to to exit.")


silly_name_generator(funny_first_names, funny_last_names)
