# Tool 2: Network Packet Analyzer
# pip install scapy
# Display basic packet information
from scapy.all import AsyncSniffer, get_if_list, wrpcap, IP, TCP, UDP, ICMP
from pathlib import Path
from datetime import datetime
import time


# Display available network interfaces
def select_interface():
    # Finds available interfaces for the user to select from
    interfaces = get_if_list()
    print("\n--- AVAILABLE NETWORK INTERFACES ---")
    if not interfaces:
        print("No network interfaces found. Please check your network settings.")
        return None
    for index, interface in enumerate(interfaces, start=1):
        print(f"{index}. {interface}")

    # User interface selection
    while True:
        option = input("\nSelect an interface (Press 0 to cancel): ")
        if option == "0":
            return None
        try:
            int_option = int(option)
            if 1 <= int_option <= len(interfaces):
                return interfaces[int_option - 1]
            print("Invalid selection.")
        except ValueError:
            print("Please enter a number.")


# displays the packet information in a readable format
def display_packet(packet):
    # Default option selections
    source = "Unknown"
    destination = "Unknown"
    protocol = "Other"

    # checks source and destination IP addresses
    if packet.haslayer(IP):
        source = packet[IP].src
        destination = packet[IP].dst

    # checks protocol type
    if packet.haslayer(TCP):
        protocol = "TCP"
    elif packet.haslayer(UDP):
        protocol = "UDP"
    elif packet.haslayer(ICMP):
        protocol = "ICMP"

    # packet scan format
    print(f"\n[{protocol}] Src IP: {source} -> Dest. IP: {destination} | {len(packet)} bytes")


# Ask user for how long they'd like to scan for (seconds). 600 secs = 10 minutes which is unecessary
def get_time():
    while True:
        try:
            duration = int(input("\nPlease Enter the Scan Duration in Seconds: "))
            if 0 < duration <= 600:
                return duration
            else:
                print("\nPlease enter a number between 0 and 600.")
        except ValueError:
            print("\nPlease enter a valid number.")


# defines packet_callback
def packet_callback(packet):
    display_packet(packet)


# captures network traffic
def capture_packets(interface, duration):
    print("\n--- CAPTURE STARTED ---")
    print(f"Interface: {interface}")
    print(f"Duration: {duration} seconds")
    print(datetime.now().strftime('%Y%m%d_%H%M%S'))
    print("Press CTRL+C to stop the capture early.")

    # Async will allow packets to be sent and CLI interruptions while capturing traffic
    sniffer = AsyncSniffer(
        iface=interface,
        prn=packet_callback,
        store=True
    )

    # Capturing process
    try:
        sniffer.start()
        start_time = time.monotonic()
        while time.monotonic() - start_time < duration:
            time.sleep(0.2)
        packets = sniffer.stop()
    except KeyboardInterrupt:
        print("\n\nCapture interrupted by user.")
        if sniffer.running:
            packets = sniffer.stop()
        else:
            packets = sniffer.results or []
    return packets


# Display capture statistics
def capture_summary(packets):
    print("\n" + "*" * 45)
    print("CAPTURE SUMMARY:")
    print("*" * 45 + "\n")

    # if no packets were captured, will return this message
    if not packets:
        print("\nNo packets were captured.")
        return

    print(f"Total packets captured: {len(packets)}")
    protocols = {}
    # retrieves packet information
    for packet in packets:
        if packet.haslayer(TCP):
            protocol = "  TCP"
        elif packet.haslayer(UDP):
            protocol = "  UDP"
        elif packet.haslayer(ICMP):
            protocol = "  ICMP"
        else:
            protocol = "Other"
        protocols[protocol] = protocols.get(protocol, 0) + 1

    print("\nProtocol Breakdown:")
    for protocol, count in protocols.items():
        print(f"{protocol}: {count}")
    print("\n")
    print("*" * 45)


# Save packet capture to .pcap file in Scan Files
def save_capture(packets):
    choice = input("\nWould you like to save this capture? (y/n): ").strip().lower()

    if choice not in ("y", "yes"):
        print("Capture was not saved.")
        return

    # creates "whatcha_scan_files" directory inside Tools
    save_folder = Path(__file__).resolve().parent / "whatcha_scan_files"

    # creates timestamped file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}.pcap"
    filepath = save_folder / filename

    # Saving the file
    try:
        save_folder.mkdir(parents=True, exist_ok=True)
        wrpcap(str(filepath), packets)
        print(f"\nScan successfully saved!")
        print(f"Location: {filepath}")
    except Exception as error:
        print(f"\nUnable to save capture: {error}")


# Main tool function
def run_network():
    print("\n\n" + "=" * 45)
    print("            WHATCHA DOIN'?")
    print("       NETWORK PACKET ANALYZER")
    print("=" * 45)

    try:
        interface = select_interface()
        if interface is None:
            print("\nReturning to main menu...")
            time.sleep(2)
            return
        duration = get_time()
        packets = capture_packets(interface, duration)
        capture_summary(packets)
        save_capture(packets)
    except PermissionError:
        print("\nPermission denied.")
    except Exception as error:
        print(f"\nAn error occurred: {error}")
    input("\nPress Enter to return to the main menu...")
    time.sleep(2)
