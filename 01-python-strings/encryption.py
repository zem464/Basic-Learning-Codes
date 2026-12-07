# Write a Python Script that will accept a string as a plain text and then the program will encrypt 
# it using the following character substitute:
# 'a' = *, 'e' = &, 'i' = # , 'o' = + 'u' = !

def encrypt_text(plain_text):
    # A dictionary makes character replacement much cleaner and faster
    cipher_map = {
        'a': '*',
        'e': '&',
        'i': '#',
        'o': '+',
        'u': '!'
    }
    
    try:
        # Replace matching lowercase letters, otherwise keep the original character
        return "".join(cipher_map.get(char.lower(), char) for char in plain_text)
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# Continuous loop for user input
while True:
    text_input = input("Input a plaintext (or type 'exit' to quit): ")
    
    # 1. Check if the user wants to stop the loop
    if text_input.strip().lower() == 'exit':
        print("Exiting program.")
        break
        s
    # 2. Check if the input is empty
    if not text_input.strip():
        print("Input cannot be empty. Please enter a valid plaintext.\n")
        continue  # Skips the rest of the loop and asks for input again

    # 3. Encrypt and display the result, then the loop automatically repeats
    text_output = encrypt_text(text_input)
    print(f"Encrypted text: {text_output}\n")