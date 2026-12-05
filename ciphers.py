
alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]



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


if __name__ == "__main__":

    text=input("enter text")
    shift = int(input("enter shift"))

    x= caesar_encrypt("wassapbruh",6)
    print(f"encrypted: {x}")

    print(f"decrypted: {caesar_decrypt(x,6)}")