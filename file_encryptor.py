from cryptography.fernet import Fernet
import os

def generate_key():
    """
    Generates a key and saves it into a file named 'secret.key'.
    Keep this key safe! If you lose it, you cannot decrypt your files.
    """
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("✨ Key 'secret.key' generated successfully! Keep it secret, keep it safe! ✨")

def load_key():
    """
    Loads the key from the current directory named `secret.key`.
    """
    try:
        return open("secret.key", "rb").read()
    except FileNotFoundError:
        print("🛑 Error: 'secret.key' not found. Generate a key first.")
        return None

def encrypt_file(filename, key):
    """
    Given a filename and a key, it encrypts the file and writes it to
    a new file with a '.enc' extension.
    """
    f = Fernet(key)
    
    try:
        with open(filename, "rb") as file:
            # read all file data
            file_data = file.read()
    except FileNotFoundError:
        print(f"🛑 Error: The file '{filename}' was not found.")
        return

    # encrypt data
    encrypted_data = f.encrypt(file_data)

    # write the encrypted file
    encrypted_filename = filename + ".enc"
    with open(encrypted_filename, "wb") as file:
        file.write(encrypted_data)
    
    print(f"✅ File '{filename}' encrypted successfully to '{encrypted_filename}'!")

def decrypt_file(filename, key):
    """
    Given a filename (must be a .enc file) and a key, it decrypts the file
    and writes it back to its original name.
    """
    f = Fernet(key)

    if not filename.endswith(".enc"):
        print("🛑 Error: Please provide an encrypted file (ending with .enc).")
        return

    try:
        with open(filename, "rb") as file:
            # read the encrypted data
            encrypted_data = file.read()
    except FileNotFoundError:
        print(f"🛑 Error: The file '{filename}' was not found.")
        return
        
    try:
        # decrypt data
        decrypted_data = f.decrypt(encrypted_data)
    except Exception as e:
        print(f"🛑 Error: Failed to decrypt. The key may be incorrect or the file corrupted. Details: {e}")
        return

    # write the original file
    original_filename = os.path.splitext(filename)[0]
    with open(original_filename, "wb") as file:
        file.write(decrypted_data)
        
    print(f"✅ File '{filename}' decrypted successfully to '{original_filename}'!")


# --- Main execution part ---
if __name__ == "__main__":
    while True:
        print("\n--- File Encryptor/Decryptor ---")
        print("1. Generate a new encryption key")
        print("2. Encrypt a file")
        print("3. Decrypt a file")
        print("4. Exit")
        
        choice = input("Enter your choice (1/2/3/4): ")

        if choice == '1':
            generate_key()
        
        elif choice == '2':
            key = load_key()
            if key:
                file_to_encrypt = input("Enter the path of the file to encrypt: ")
                encrypt_file(file_to_encrypt, key)

        elif choice == '3':
            key = load_key()
            if key:
                file_to_decrypt = input("Enter the path of the file to decrypt (e.g., myfile.txt.enc): ")
                decrypt_file(file_to_decrypt, key)

        elif choice == '4':
            print("👋 Goodbye!")
            break
            
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")