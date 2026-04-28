from datetime import datetime
from security import encrypt_password, decrypt_password

def add_account(accounts):
    site = input("Nhap website: ")
    username = input("Nhap username: ")
    password = input("Nhap password: ")

    acc = {
        "site": site,
        "username": username,
        "password": encrypt_password(password),
        "created_date": datetime.now().strftime("%Y-%m-%d")
    }

    accounts.append(acc)
    print("Da them tai khoan")

def show_accounts(accounts):
    if not accounts:
        print("Chua co du lieu")
        return

    for i, acc in enumerate(accounts, 1):
        created = acc.get("created_date", "Khong co")

        real_pw = decrypt_password(acc["password"])
        hidden_pw = "*" * len(real_pw)

        print(
            i,
            acc["site"],
            "-",
            acc["username"],
            "-",
            hidden_pw,
            "-",
            created
        )

def show_real_password(accounts):
    if not accounts:
        print("Chua co du lieu")
        return

    for i, acc in enumerate(accounts, 1):
        print(i, acc["site"], "-", acc["username"])

    try:
        choose = int(input("Chon tai khoan muon xem: ")) - 1

        if 0 <= choose < len(accounts):
            pw = decrypt_password(accounts[choose]["password"])
            print("Password that:", pw)
        else:
            print("Khong hop le")

    except:
        print("Du lieu sai")