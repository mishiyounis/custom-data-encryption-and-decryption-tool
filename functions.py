import os  

def encrypt(text, shift=5):
    #Encrypt text using Caesar cipher
    result = ""
    shift = shift % 26
    
    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result

def decrypt(encrypted_text, shift=5):
     #Decrypt text using Caesar cipher
    result = ""
    shift = shift % 26
    
    for char in encrypted_text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - 65 - shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            result += char
    return result

def save_to_file(data, filename):
    #Save encrypted data to a file
    try:
        with open(filename, "w") as file:
            file.write(data)
        print(f"\n Data saved to {filename}")
    except Exception as e:
        print(f" Error saving file: {e}")

def delete_file(filename):
    #delete file
    try:
        if not os.path.exists(filename):
            print(f" File {filename} not found!")
            return False
        os.remove(filename)
        print(f"\n file '{filename}' deleted successfully!")
        return True
    except Exception as e:
        print(f" Error deleting file: {e}")
        return False
        
def load_from_file(filename):
    #Load encrypted data from a file
    try:
        if not os.path.exists(filename):
            print(f" File {filename} not found!")
            return None
        
        with open(filename, "r") as file:
            data = file.read()
        print(f"\n Data loaded from {filename}")
        return data
    except Exception as e:
        print(f" Error loading file: {e}")
        return None