import random
import string

def generate_password(length):
    # Combine letters, digits, and special characters
    characters = string.ascii_letters + string.digits + string.punctuation
    # Randomly choose characters for the password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("=== Password Generator ===")
    # Ask user for desired password length
    while True:
        try:
            length = int(input("Enter the desired password length: "))
            if length <= 0:
                print("Length must be greater than 0. Try again.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
    
    # Generate and display password
    password = generate_password(length)
    print("\nGenerated Password: ", password)

if __name__ == "__main__":
    main()