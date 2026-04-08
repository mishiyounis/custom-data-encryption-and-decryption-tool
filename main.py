import os
from functions import *


def main():
    print("\n"+"^"*70)
    print("     WELCOME TO CUSTOM ENCRYPTION AND DECRYPTION SYSTEM     ")
    print("^"*70)

    while True:
        print("\n"+"-"*50)
        print("\n1. Encrypt Data")
        print("\n2. Decrypt Data")
        print("\n3. Save Encryted data to file")
        print("\n4. Load and Decrypt data from file")
        print("\n5. Delete encrypted file")
        print("\n6. Exit")
        print("-"*50)

        choice = input("enter your choice 1 to 6: ")

        if choice == "1":
            text = input("\nEnter text to encrypt: ")
            shift = int(input("Enter shift value (1-25): "))
            encrypted = encrypt(text, shift)
            print(f"\n Encrypted text: {encrypted}")
            
        elif choice == "2":
            text = input("\nEnter text to decrypt: ")
            shift = int(input("Enter shift value (1-25): "))
            decrypted = decrypt(text, shift)
            print(f"\n Decrypted text: {decrypted}")
            
        elif choice == "3":
            text = input("\nEnter text to encrypt and save: ")
            shift = int(input("Enter shift value (1-25): "))
            encrypted = encrypt(text, shift)
            filename = input("Enter filename to save (e.g., data.txt): ")
            save_to_file(encrypted, filename)
            
        elif choice == "4":
            filename = input("\nEnter filename to load: ")
            shift = int(input("Enter shift value used for encryption: "))
            encrypted_text = load_from_file(filename)
            if encrypted_text:
                decrypted = decrypt(encrypted_text, shift)
                print(f"\n Decrypted text: {decrypted}")

        elif choice == "5":
            filename = input("\nEnter filename to delete: ")
            confirm = input(f" are you sure to delete this file '{filename}'? (y/n): ").lower()
            
            if confirm == 'y':
                delete_file(filename)
            else:
                print("\n deletion cancelled.")     
            
        elif choice == "6":
            print("\n~~~~~~~~~~ GOODBYE!~~~~~~~~~~~")
            break
        else:
            print("Invalid choice. Enter 1-5.")

if __name__ == "__main__":
    main()