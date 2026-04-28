from account_manager import *
from security import *
from search_tools import *
from warning_tools import *
import file_handler

def show_menu():
    print("\n===== QUAN LY MAT KHAU =====")
    print("1. Them tai khoan")
    print("2. Xem danh sach")
    print("3. Tim kiem")
    print("4. Tao mat khau")
    print("5. Kiem tra trung lap")
    print("6. Nhac doi mat khau")
    print("0. Thoat")

def main():
    accounts = file_handler.load_file()

    while True:
        show_menu()
        choice = input("Nhap lua chon: ").strip()

        if choice == "1":
            add_account(accounts)

        elif choice == "2":
            show_accounts(accounts)

        elif choice == "3":
            search_account(accounts)

        elif choice == "4":
            generate_password()

        elif choice == "5":
            duplicate_warning(accounts)

        elif choice == "6":
            remind_change(accounts)

        elif choice == "0":
            file_handler.save_file(accounts)
            print("Da luu du lieu. Tam biet.")
            break

        else:
            print("Lua chon khong hop le!")

if __name__ == "__main__":
    main()