import random
import string

def generate_password():
    print("\n ===== Password Generator ===== ")
    
    while True:
        try:
            length = int(input("Enter password length (minimum 6): "))
            if length < 6:
                print(" Password length should be at least 6 characters.")
                continue
            break
        except ValueError:
            print(" Please enter a valid number!")

    letters = string.ascii_letters
    numbers = string.digits
    symbols = "!@#$%^&*()_+-="

    all_characters = letters + numbers + symbols

    password = "".join(random.choice(all_characters) for _ in range(length))

    print(f"\n Generated Password: {password}")
    print(" Password created successfully!\n")


def main():
    while True:
        print("1. Generate Password")
        print("2. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            generate_password()
        elif choice == '2':
            print(" Thank you for using Password Generator!")
            break
        else:
            print(" Invalid choice. Try again.\n")


main()