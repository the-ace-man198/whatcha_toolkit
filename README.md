# whatcha_toolkit
A Python-script based toolkit meant for nosy cybersecurity students who want to know more about what's going on around them.

## Tools

### Whatcha Up To? - WHOIS Lookup
A WHOIS lookup tool used to gather publicly available registration information about a specified domain.

**Requirements:**
Python module: python-whois

**Installation (APT – Debian/Kali/Ubuntu):**
`sudo apt install python3-whois`


### Whatcha Doin'? - Network Monitoring Tool
A network monitoring tool that captures packet information over a user-selected network interface.

**Features:**
- Specify the network interface to monitor.
- Set the duration of the capture (maximum 10 minutes).
- Option to save completed captures as .pcap files.
- Saved captures are stored in the Tools/whatcha_scan_files/ directory.

**Viewing Captures:**
Saved .pcap files can be opened and analyzed using:
- Wireshark (Graphical interface)
- tshark (Command-line interface)

**Requirements:**
Python module: scapy

**Installation (APT – Debian/Kali/Ubuntu):**
`sudo apt install python3-scapy`

**NOTE: Permissions Error:**
If you encounter a Permission denied error while running a network scan, launch the main menu script with elevated privileges:
`sudo python3 main_toolkit_whatcha.py`


### Base64 Encoder/Decoder
A simple Base64 encoding and decoding tool.

**Requirements:**
This script only relies on Python's built-in library's. No additional module installations are required.

*Note: Base64 is an encoding method, not encryption. It does not provide security or protect sensitive information.*


## Installation
1. Clone the Repository
`git clone <repository-url>`
Navigate into the project directory:
`cd /path/whatcha_toolkit`

2. Install Dependencies
Using pip (Virtual Environment):
`pip install -r requirements.txt`

Or, on Debian/Kali/Ubuntu systems, install the required packages using apt:
`sudo apt install python3-scapy python3-whois`

## Usage
The toolkit must be launched through the main menu script. Individual tools are accessed through the menu and cannot be run individually unless the script is modified.

**Running the Main Menu:**
`python3 main.py`

To exit the toolkit and return to the terminal, select the Exit option from the main menu.

## Project Structure

whatcha_toolkit
│
|-- main_toolkit_whatcha.py
├-- requirements.txt
│-- README.md
|-- .gitignore
|
└── Tools/
    ├-- network_whatcha.py
    ├-- whois_whatcha.py
    ├-- base64_whatcha.py
    |-- __init__.py
    │
    └── whatcha_scan_files/
        └── (Saved .pcap files from network_whatcha.py)


## Disclaimer
This toolkit is intended for educational and authorized purposes only. Do not run this toolkit on system without approval from administrators. 
