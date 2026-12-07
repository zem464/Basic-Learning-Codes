# Write a Python Script that will accept a string as encrypted text and then the program will 
# decrypt it using the following character substitute:
# 'a' = *, 'e' = & , 'i' = # , 'o' = + 'u' = !

def decrypt_text(encrypted_text):
    # Map each symbol back to its original vowel
    decipher_map = {
        '*': 'a',
        '&': 'e',
        '#': 'i',
        '+': 'o',
        '!': 'u'
    }
    
    try:
        # Swap matching symbols for vowels, leaving all other characters intact
        return "".join(decipher_map.get(char, char) for char in encrypted_text)
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# Continuous loop for user input
while True:
    encrypted_input = input("Input the encrypted text (or type 'exit' to quit): ")
    
    # 1. Check if the user wants to stop the loop
    if encrypted_input.strip().lower() == 'exit':
        print("Exiting program.")
        break
        
    # 2. Check if the input is empty
    if not encrypted_input.strip():
        print("Input cannot be empty. Please enter valid encrypted text.\n")
        continue

    # 3. Decrypt and display the result, then repeat
    decrypted_output = decrypt_text(encrypted_input)
    print(f"Decrypted text: {decrypted_output}\n")