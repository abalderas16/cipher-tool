text = "Wicd Qc Kx Rri Nkvi"
custom_key = 'key' #Note that on vigenere we are using the numbers of each letter in the word in this example p in "python" is number 15 in the alphabet therefore, we count from H + 15 = w as the return.
def vigenere(message, key, direction = 1):
    key_index = 0
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    final_message = ''
    
    for char in message:
#Append any non-letter character to the message
        if not char.isalpha():
            final_message += char
        elif char.isupper():
            key_char = key[key_index % len(key)]
            key_index += 1   
            offset = alphabet.index(key_char.lower())
            index = alphabet.find(char.lower())
            new_index = (index + offset*direction) % len(alphabet)
            final_message += alphabet[new_index].upper()
        elif char.islower():
            key_char = key[key_index % len(key)]
            key_index += 1
            offset = alphabet.index(key_char.lower())
            index = alphabet.find(char) 
            new_index = (index + offset*direction) % len(alphabet)
            final_message += alphabet[new_index]
    return final_message

def encrypt(message, key):
    return vigenere(message, key)

def decrypt(message, key):
    return vigenere(message, key, -1)

#print(f'\nEncrypted text: {text}')
#print(f'Key: {custom_key}')
decryption = decrypt(text, custom_key)
#print(f'\nDecryption secrect message: {decryption}\n')
# --- quick tests to verify correctness ---
assert decrypt(encrypt("Hello World!", "key"), "key") == "Hello World!"
assert decrypt(encrypt("Data Engineer", "python"), "python") == "Data Engineer"
assert decrypt(encrypt("ABC xyz", "a"), "a") == "ABC xyz"  # key 'a' = no shift

def main():
    mode = input("Encrypt or Decrypt? (e/d): ").strip().lower()
    msg = input("Enter your message: ")
    key = input("Enter key (letters only): ").strip()

    if not key or not key.isalpha():
        print("Key must contain letters only and cannot be empty.")
        return

    if mode == 'e':
        print("Encrypted:", encrypt(msg, key))
    elif mode == 'd':
        print("Decrypted:", decrypt(msg, key))
    else:
        print("Invalid choice. Use 'e' or 'd'.")

if __name__ == "__main__":
    # quick tests run when you execute the script
    assert decrypt(encrypt("Hello World!", "key"), "key") == "Hello World!"
    assert decrypt(encrypt("Data Engineer", "python"), "python") == "Data Engineer"
    assert decrypt(encrypt("ABC xyz", "a"), "a") == "ABC xyz"

    # then launch the mini tool
    main()
