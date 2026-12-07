# Program that asks the user for plaintext or ciphertext (all uppercase letters, no spaces)
# and a keyword (all uppercase letters) to encrypt or decrypt using the Vigenère cipher.

# Define function to generate a repeating keyword matching the text length
def generate_key(text, key):
    key = list(key)

    # If the text and key are already the same length, return the key as a string
    if len(text) == len(key):
        return "".join(key)
    else:
        # Repeat the keyword characters until it matches the length of the text
        for i in range(len(text) - len(key)):
            key.append(key[i % len(key)])
        return "".join(key)

# Define function to encrypt the plaintext message
def encryption(message, key):
    encrypt_message = []

    # Loop through each character, add their ASCII values modulo 26, and convert back to A-Z
    for i in range(len(message)):
        x = (ord(message[i]) + ord(key[i])) % 26
        x += ord('A')
        encrypt_message.append(chr(x))
    return "".join(encrypt_message)

# Define function to decrypt the ciphertext message
def decryption(ciphertext, key):
    decrypt_message = []

    # Loop through each character, subtract the key shift (+ 26 to stay positive), and convert back to A-Z
    for i in range(len(ciphertext)):
        x = (ord(ciphertext[i]) - ord(key[i]) + 26) % 26
        x += ord('A')
        decrypt_message.append(chr(x))
    return "".join(decrypt_message)

if __name__ == "__main__":
    # Continuous loop so the user can run multiple encryptions or decryptions
    while True:
        # Ask the user whether to encrypt, decrypt, or exit
        choice = input("Choose an option - (E)ncrypt, (D)ecrypt, or (EXIT): ").strip().upper()

        # Stop the continuous loop if the user types EXIT
        if choice == 'EXIT':
            print("Exiting program.")
            break

        # Restart the loop if the user enters an invalid menu choice
        if choice not in ('E', 'D'):
            print("Invalid option. Please enter E, D, or EXIT.\n")
            continue

        # Ask for the message or ciphertext and verify it is strictly uppercase letters with no spaces
        text = input("Enter the text (all UPPERCASE letters, no spaces): ").strip()
        if not text.isalpha() or not text.isupper():
            print("Invalid text. Use ONLY uppercase letters (A-Z) with no spaces or numbers.\n")
            continue

        # Ask for the keyword and verify it is strictly uppercase letters with no spaces
        keyword = input("Enter the keyword (all UPPERCASE letters, no spaces): ").strip()
        if not keyword.isalpha() or not keyword.isupper():
            print("Invalid keyword. Use ONLY uppercase letters (A-Z) with no spaces.\n")
            continue

        # Generate the full-length keyword
        key = generate_key(text, keyword)

        # Encrypt or decrypt based on the user's choice and print the result
        if choice == 'E':
            result = encryption(text, key)
            print(f"Encrypted message: {result}\n")
        else:
            result = decryption(text, key)
            print(f"Decrypted message: {result}\n")
