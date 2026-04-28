def search_account(accounts):
    keyword = input("Nhap ten website can tim: ").lower().strip()

    found = False

    for acc in accounts:
        if keyword in acc["site"].lower():
            print("\nTim thay:")
            print("Website :", acc["site"])
            print("Username:", acc["username"])
            print("Password:", acc["password"])
            found = True

    if not found:
        print("Khong tim thay tai khoan")