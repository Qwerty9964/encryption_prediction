import ciphers as c
import random


alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
texts=["hi","building","sup","eyyyyyyy","yemen"]
ciphers = []

for text in texts:

    if random.randint(1,2) == 1:
        encrypted_text = c.caesar_encrypt(text, random.randint(1,25))
        ciphers.append(encrypted_text)
    else:
        encrypted_text = c.atbash_encrypt(text)
        ciphers.append(encrypted_text)


print(ciphers)