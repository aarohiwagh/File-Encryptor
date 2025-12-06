from cryptography.fernet import Fernet

# Save key to a file
def write_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("✔ Key generated: secret.key file created")

# Load key from file
def load_key():
    return open("secret.key", "rb").read()

# Encrypt file
def encrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted_data = f.encrypt(data)

    with open(filename, "wb") as file:
        file.write(encrypted_data)

    print(f"✔ Encrypted: {filename}")

# Decrypt file
def decrypt_file(filename):
    key = load_key()
    f = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = f.decrypt(encrypted_data)

    with open(filename, "wb") as file:
        file.write(decrypted_data)

    print(f"✔ Decrypted: {filename}")

# ------- Main Program -------
print("\n--- File Encryption / Decryption Tool ---")
print("1. Generate Key")
print("2. Encrypt File")
print("3. Decrypt File")

choice = input("\nEnter choice (1/2/3): ")

if choice == "1":
    write_key()

elif choice == "2":
    file = input("Enter file name to encrypt: ")
    encrypt_file(file)

elif choice == "3":
    file = input("Enter file name to decrypt: ")
    decrypt_file(file)

else:
    print("Invalid choice")
