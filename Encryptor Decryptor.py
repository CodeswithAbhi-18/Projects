#Caesar Cipher method used to encrypt and decrypt data entered.

import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]|;:,.<>?/`~"
print()
print("Seed must be from 10,000 to 99,999 only")
seed = int(input("Enter the seed: "))
if seed < 9999:
    print("Seed not applicable")
    exit(0)
elif seed > 99999:
    print("Seed not applicable")
    exit(0)

seed_value = seed
random.seed(seed_value)  
shuffled_letters = ''.join(random.sample(letters, len(letters)))

num_letter = len(letters)
#function used for encryption
def encrypt(plaintext, key):
    ciphertext = ''
    for letter in plaintext:
        if not letter == ' ':
            index = shuffled_letters.find(letter)
            if index == -1:
                ciphertext += letter
            else:
                new_index = index + key
                if new_index >= num_letter:
                    new_index -= num_letter
                ciphertext += shuffled_letters[new_index]
    return ciphertext

#function used for decryption
def decrypt(ciphertext, key):
    plaintext = ''
    for letter in ciphertext:
        if not letter == ' ':
            index = shuffled_letters.find(letter)
            if index == -1:
                plaintext += letter
            else:
                new_index = index - key
                if new_index < num_letter:
                    new_index = (index - key) % len(letters)
                    plaintext += shuffled_letters[new_index]

    return plaintext

print()
print("Encryptor and Decryptor")
print()

print("Encrypt or Decrypt? ")
user_input = input('e/d: ').lower()

if user_input == 'e':
    print("Encryption")
    print()
    print("Key must be from 1- 89 only")
    key = int(input("Enter the key :"))
    if key < 1:
        print("Key not applicable")
        exit(0)
    elif key > 89:
        print("Key not applicable")
        exit(0)
    text = input("Enter the text: ")
    ciphertext = encrypt(text, key)
    print(f'Ciphertext: {ciphertext}')

elif user_input == 'd':
    print()
    print("Key must be from 1- 89 only")
    key = int(input("Enter the key (1-89):"))
    if key < 1:
        print("Key not applicable")
        exit(0)
    elif key > 89:
        print("Key not applicable")
        exit(0)
    text = input("Enter the text: ")
    plaintext = decrypt(text, key)
    print(f'Plaintext: {plaintext}')