def add_account(accounts):
    site = input("Nhap website: ")
    username = input("Nhap username: ")
    password = input("Nhap password: ")

    acc = {
        "site": site,
        "username": username,
        "password": password
    }

    accounts.append(acc)
    print("Da them tai khoan")

def show_accounts(accounts):
    if not accounts:
        print("Chua co du lieu")
        return

    for i, acc in enumerate(accounts, 1):
        print(i, acc["site"], "-", acc["username"])