# Base64 encoder/decoder
import base64
import time

# Encoder function
def encode(text):
    try:
        text_bytes = text.encode("utf-8")
        base64_bytes = base64.b64encode(text_bytes)
        en_results = base64_bytes.decode("utf-8")
        print(f"\nBase64 Encoded Text: {en_results}\n")
        time.sleep(2)
    except Exception as e:
        print(f"\nAn Error Occurred: {e}. Please check the format of the input and try again.")
        time.sleep(2)

# Decoder function
def decode(encoded_text):
    try:
        decoded_bytes = base64.b64decode(encoded_text, validate=True)
        de_results = decoded_bytes.decode("utf-8")
        print(f"\nBase64 Decoded Text: {de_results}\n")
        time.sleep(2)
    except Exception as e:
        print(f"\nAn error occurred: {e}. Please check the format of the input and try again.")
        time.sleep(2)

# Main menu function
def run_base64():
    print("\n\n" + "=" * 45)
    print("        WHATCHA LOOK LIKE?")
    print("      BASE64 ENCODE / DECODE")
    print("=" * 45)
    while True:
        choice = input("\nPlease Select Encode [E] or Decode [D] (Press 0 to return to the main menu): ").lower().strip()
        if choice == "e" or choice == "encode":
            print(f"\n\n*** ENCODER SELECTED ***")
            text = input("\nPlease enter the text you'd like to encode: ")
            encode(text)
        elif choice == "d" or choice == "decode":
            print(f"\n\n*** DECODER SELECTED ***")
            encoded_text = input("\nPlease enter Base64 Encoded Text to decode: ")
            decode(encoded_text)
        elif choice == "0":
            time.sleep(2)
            break
        else:
            print("\nIncorrect choice. Please Type E or D.")
