# WHOIS Lookup
# pip install python-whois
import whois
import time

# Displays results to terminal
def results(domain):
    try:
        domain_info = whois.whois(domain)
        print("\n   *** WHOIS RESULTS ***")
        if not domain_info or not domain_info.domain_name:
            print(f"No WHOIS record was found for {domain}. Please check you spelling or ensure it is registered.")
            return

        print(f"Domain Name:       {domain_info.domain_name}"
            f"\nRegistrar:         {domain_info.registrar}"
            f"\nRegistration Date: {domain_info.creation_date}"
            f"\nExpiration Date:   {domain_info.expiration_date}"
            f"\nStatus:            {domain_info.status}"
            f"\nName Servers:      {domain_info.name_servers}")
    except Exception as e:
        print(f"Error: {e}")

# Main function to run
def run_whois():
    print("\n\n" + "=" * 45)
    print("           WHATCHA UP TO?")
    print("            WHOIS LOOKUP")
    print("=" * 45)

    domain = input("Please enter a domain name (e.g. example.com): ")
    # if user doesn't enter any value
    if not domain:
        print("No domain was entered")
        input("Press Enter to return to the main menu...")
        time.sleep(1)
        return
    try:
        results(domain)
    except Exception as e:
        print(f"Error: {e}")
    input("\nPress Enter to return to the main menu...")
    time.sleep(2)
