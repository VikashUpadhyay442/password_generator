from colorama import Fore,init,Style
init(autoreset=True)

def length():
    while True:
        try:
            length=int(input(Fore.MAGENTA+"How many character password do you need:\n"))
            if length<1:
                raise ValueError
        except ValueError:
            print(Fore.RED+"Please choose a positive number.")
        else:
            return length

def symbols():
    while True:
        try:
            symbol=input(Fore.MAGENTA+"Would you like to add symbols to your password(Yes/No):\n").lower()
            if symbol == "yes":
                return True
            elif symbol == "no":
                return False
            else:
                raise ValueError
        except ValueError:
            print(Fore.RED+"Please write Yes or No.")

def multiple():
    while True:
        try:
            many=input(Fore.MAGENTA+"Would you like to generate multiple passwords(Yes/No):\n")
            if many == "yes":
                return True
            elif many == "no":
                return False
            else:
                raise ValueError
        except ValueError:
            print(Fore.RED+"Please write Yes or No.")


def strength(length,symbol):
    if length>=8 and symbol:
        print(Fore.GREEN+Style.BRIGHT+("Strong")) 
    elif length >=12:
        print(Fore.YELLOW+Style.BRIGHT+"Moderate")
    else:
        print(Fore.RED+Style.BRIGHT+"Weak")
