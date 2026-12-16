# Whatcha Main Menu
from Tools.network_whatcha import run_network
from Tools.whois_whatcha import run_whois
from Tools.base64_whatcha import run_base64
import time

#Main Menu function
def main_menu():
    while True:
        try:
            print("\n\n" + ">" * 50)
            print(f"       ~ WHATCHA? TOOLKIT MAIN MENU ~"
                f"\n1. Whatcha Up To? - WHOIS Lookup"
                f"\n2. Whatcha Doin'? - Network Packet Analyzer"
                f"\n3. Whatcha Look Like? - Base64 Encode/Decoder"
                f"\n4. Exit")
            print("<" * 50)
            option = input("\nPlease Select an Option (1-4): ")
            if option == "1":
                run_whois()
            elif option == "2":
                run_network()
            elif option == "3":
                run_base64()
            elif option == "4":
                print("\n\nExiting the toolkit... Btw, whatcha learn from that?")
                time.sleep(2)
                break
            else:
                print("Invalid Option. Please select 1, 2, 3, or 4.")
                time.sleep(1)
        except Exception as e:
            print(f"An Error Occured: {e}")

# Toolkit banner. Will only appear when main menu is initially opened.
print(f"\n\n                       ???                         ???              ???                             ???"
      f"\n                      ???                         ???              ???                           ??? ???"
      f"\n                     ???                       ???????            ???                           ?   ???"
      f"\n                    ???                         ???              ???                               ???"
      f"\n???           ???  ??? ??????      ???????     ???    ????????  ??? ??????       ???????       ???"
      f"\n???    ??   ???   ????     ???   ???     ??   ???  ???         ????     ???   ???      ??   ???"
      f"\n???  ???? ???   ???       ??? ???      ???   ???  ???         ???       ??? ???      ???"
      f"\n????  ????     ???       ???   ???????? ??  ???    ????????  ???       ???   ???????? ??  ???")

print(f"\n\n        Welcome to Whatcha! A Python script toolkit made for nosy people who just want to know what's going on around them."
      f"\n        Created by: Gracie Fingas")
enter_menu = input("\n-----> Press Enter to proceed to the Main Menu: ")

if __name__ == "__main__":
    main_menu()