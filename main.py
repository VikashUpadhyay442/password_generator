from utils import Generator #class to generate password
from colorama import Fore,init,Style,Back #to add colors to CLI
import utils.choice as choice#module for choices
init(autoreset=True)


def main():
    print(Fore.CYAN+"WELCOME TO PASSWORD GENERATOR")
    print(Fore.GREEN+"-------------------------------------------------")
    print(Fore.CYAN+"Here you can generate password of any length.\n")

    length=choice.length()#get desired password length
    generator=Generator(length)
    print(Fore.YELLOW+f"{length} long password being generated.\n")

    symbol=choice.symbols()#know if user wants symbol
    if symbol:
        generator.symbol()
        print(Fore.YELLOW+"Your password will contain symbols\n")
    else:
         print(Fore.YELLOW+"Your password won't contain symbols\n")
    
    multiple=choice.multiple()#know if user want multiple passwords at once
    if multiple:
        generator.multiple()
        print(Fore.YELLOW+"Your multiple passwords are being generated\n")
        print(Fore.GREEN+"Your passwords are:\n")
        for i in generator.many:
            print(Fore.BLUE+Style.BRIGHT+Back.WHITE+i+" ")
    else:
        print(Fore.GREEN+"Your password is:\n")
        generator.calculate()
        print(Fore.BLUE+Style.BRIGHT+Back.WHITE+generator.password+" ")
    

    print(Fore.CYAN+"\nPassword strength meter:")
    choice.strength(length,symbol)

if __name__== "__main__":#checks if current file is running
    main()