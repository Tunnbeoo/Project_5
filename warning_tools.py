from datetime import datetime

def duplicate_warning(accounts):
    found = False

    for i in range(len(accounts)):
        for j in range(i + 1, len(accounts)):
            if accounts[i]["password"] == accounts[j]["password"]:
                print("\nCanh bao trung mat khau:")
                print(accounts[i]["site"], "-", accounts[i]["username"])
                print(accounts[j]["site"], "-", accounts[j]["username"])
                found = True

    if not found:
        print("Khong co mat khau trung lap")

def remind_change(accounts):
    try:
        months = int(input("Nhap so thang can kiem tra: "))
        today = datetime.now()

        found = False

        for acc in accounts:
            created = datetime.strptime(acc["created_date"], "%Y-%m-%d")

            diff_month = (today.year - created.year) * 12 + (today.month - created.month)

            if diff_month >= months:
                print("\n", acc["site"], "-", acc["username"], "- Nen doi mat khau")
                found = True

                choose = input("Doi ngay? (y/n): ").lower()

                if choose == "y":
                    new_pw = input("Nhap mat khau moi: ")
                    acc["password"] = new_pw
                    acc["created_date"] = today.strftime("%Y-%m-%d")
                    print("Da doi mat khau")

        if not found:
            print("Khong co tai khoan can doi mat khau")

    except:
        print("Du lieu khong hop le")
    try:
        months = int(input("Nhap so thang can kiem tra: "))
        today = datetime.now()

        found = False

        for acc in accounts:
            created = datetime.strptime(acc["created_date"], "%Y-%m-%d")

            diff_month = (today.year - created.year) * 12 + (today.month - created.month)

            if diff_month >= months:
                print(acc["site"], "-", acc["username"], "- Nen doi mat khau")
                found = True

        if not found:
            print("Khong co tai khoan can doi mat khau")

    except:
        print("Du lieu khong hop le")