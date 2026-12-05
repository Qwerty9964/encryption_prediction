import ciphers as c
import random


alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
texts=["hi","building"]
caesar_ciphers = []

for text in texts:

    encrypted_text = c.caesar_encrypt(text, random.randint(1,25))
    caesar_ciphers.append(encrypted_text)


print(caesar_ciphers)