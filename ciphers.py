
alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
reverse_alphabet=["z","y","x","w","v","u","t","s","r","q","p","o","n","m","l","k","j","i","h","g","f","e","d","c","b","a"]


def caesar_encrypt(text, shift):

    shift= shift % 26

    text_list = []
    encrypted_text_list=[]

    for letter in text:
        text_list.append(letter)


    for letter in text_list:
        letter_index = alphabet.index(letter)

        if letter_index+shift>25:
            print(letter_index)
            letter_index+=(shift-26)
            print(letter_index)
            
            letter = alphabet[letter_index]
            encrypted_text_list.append(letter)

        else:
            letter_index+=shift
            
            letter = alphabet[letter_index]
            encrypted_text_list.append(letter)


        
    encrypted_text = ''.join(encrypted_text_list)

    return encrypted_text

def caesar_decrypt(text, shift):

    shift = shift % 26

    text_list = []
    decrypted_text_list=[]

    for letter in text:
        text_list.append(letter)


    for letter in text_list:
        letter_index = alphabet.index(letter)

        if letter_index-shift<0:
            letter_index += (26-shift)
            letter = alphabet[letter_index]
            decrypted_text_list.append(letter)

        else:
            letter_index-=shift
            
            letter = alphabet[letter_index]
            decrypted_text_list.append(letter)
  
    decrypted_text = ''.join(decrypted_text_list)

    return decrypted_text

def atbash_encrypt(text):

    text_list = []
    encrypted_text_list = []

    for letter in text:
        text_list.append(letter)

    for letter in text_list:
        letter_index = alphabet.index(letter)

        encrypted_letter = reverse_alphabet[letter_index]

        encrypted_text_list.append(encrypted_letter)

    encrypted_text = ''.join(encrypted_text_list)

    return encrypted_text 

def atbash_decrypt(text):
    text_list = []
    decrypted_text_list=[]
    
    for letter in text:
        text_list.append(letter)
    
    for letter in text_list:
        letter_index = reverse_alphabet.index(letter)

    
        decrypted_letter = alphabet[letter_index]
        decrypted_text_list.append(decrypted_letter)
    
    decrypted_text = ''.join(decrypted_text_list)

    return decrypted_text 

if __name__ == "__main__":

    x = atbash_encrypt("baa")
    print(x)
    print(atbash_decrypt(x))