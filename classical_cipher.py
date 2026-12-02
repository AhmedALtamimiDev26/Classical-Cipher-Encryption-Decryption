import math

# ==============================
# 1. Substitution Cipher
# ==============================

def substitution_encrypt(text, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for char in text:
        if char.upper() in alphabet:
            index = alphabet.index(char.upper())
            new_char = key[index]

            if char.islower():
                new_char = new_char.lower()

            result += new_char
        else:
            result += char

    return result


def substitution_decrypt(text, key):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""

    for char in text:
        if char.upper() in alphabet:
            index = key.index(char.upper())
            new_char = alphabet[index]

            if char.islower():
                new_char = new_char.lower()

            result += new_char
        else:
            result += char

    return result


# ==============================
# 2. Caesar Cipher
# ==============================

def caesar_encrypt(text, key):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base + key) % 26 + base)
            result += new_char
        else:
            result += char

    return result


def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)


# ==============================
# 3. Affine Cipher
# ==============================

def affine_encrypt(text, a, b):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            x = ord(char) - base
            new_char = chr(((a * x + b) % 26) + base)
            result += new_char
        else:
            result += char

    return result


def affine_decrypt(text, a, b):
    if math.gcd(a, 26) != 1:
        raise ValueError("Invalid key: a must be coprime with 26")

    inverse = pow(a, -1, 26)
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            y = ord(char) - base
            new_char = chr((inverse * (y - b) % 26) + base)
            result += new_char
        else:
            result += char

    return result


# ==============================
# 4. Main Program
# ==============================

print("Classical Cipher Program")
print("1. Substitution Cipher")
print("2. Caesar Cipher")
print("3. Affine Cipher")

choice = input("Choose an option: ")
plaintext = input("Enter plaintext: ")

if choice == "1":

    key = input(
        "Enter substitution alphabet: "
    ).upper()

    if len(key) != 26 or set(key) != set("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        print("Invalid substitution key")
        exit()

    ciphertext = substitution_encrypt(plaintext, key)
    decrypted = substitution_decrypt(ciphertext, key)

elif choice == "2":

    key = int(input("Enter Caesar key: "))

    ciphertext = caesar_encrypt(plaintext, key)
    decrypted = caesar_decrypt(ciphertext, key)

elif choice == "3":

    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    if math.gcd(a, 26) != 1:
        print("Invalid key: a must be coprime with 26")
        exit()

    ciphertext = affine_encrypt(plaintext, a, b)
    decrypted = affine_decrypt(ciphertext, a, b)

else:
    print("Invalid choice")
    exit()


# ==============================
# 5. Display Results
# ==============================

print()
print("Plaintext :", plaintext)
print("Ciphertext:", ciphertext)
print("Decrypted :", decrypted)
print("Correct   :", decrypted == plaintext)