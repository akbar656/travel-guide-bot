import re,random
from colorama import Fore, init

#initialize colorama ( autoreset ensures each prints resets after use) 

init (autoreset= true)

#destination $ joke data
destination ={
    "beaches": ["Bali", "Maldives","Phuket"],
    "mountains":["Swiss Alps", "Rocky Mountains","Himalayas"],
    "cities":["Tokyo","Paris","New york"]
}

jokes =[
    "why don't you programmers like nature? to many bugs",
    "why did the computer go to the doctor? because it had a virus!"
    "why do travelers always feel warm? Because of all their hot spots!"
]

# helper function to normalize user input (remove extra spaces, make lowercase)

def normalize_input(text):
    return re.sub(r"\s+"," ",text.strip().lower)


def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + "You:")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion= random.choice(destination[preference])
        print(Fore.GREEN + f"Travelbot: how about {suggestion}?")
        print(Fore.CYAN + "TravelBOT: Do you like it(yes/no)")
        answer = input(Fore.YELLOW + "you: ").lower( )

        if answer == "yes":
            print(Fore.GREEN+ f"Travelbot: Awersome Enjoy {suggestion} !")
        elif answer == "no":
            print(Fore.RED + "TravelBot: lets try another.")
            recommend()
        else:
            print(Fore.RED + "TravelBot : I will suggest again.")
            recommend()
    else:
        print(Fore.RED + "TravelBot: Sorry, I don't have that type of destination.")

    show_help()


#offer packing tips based on user destination and duration

def packing_tips():
    print(Fore.CYAN + "TravelBot: where to?")
    location = normalize_input(input(Fore.YELLOW+ "you:"))
    print(Fore.CYAN + "TravelBot: how many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + F"TraveBot: packing tips fro {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- check the weather forecast.")

#tell a random joke
def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")


#display help menu
def show_help():
