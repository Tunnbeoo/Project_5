import random
import string
import base64

def encrypt_password(password):
    return base64.b64encode(password.encode()).decode()

def decrypt_password(password):
    return base64.b64decode(password.encode()).decode()

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*" for c in password):
        score += 1

    if score <= 1:
        return "Yeu"
    elif score <= 3:
        return "Trung binh"
    else:
        return "Manh"

def generate_password():
    try:
        length = int(input("Nhap do dai mat khau: "))

        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        password = "".join(random.choice(chars) for _ in range(length))

        print("Mat khau moi:", password)
        print("Do manh:", check_strength(password))

    except:
        print("Do dai khong hop le")