from account_manager import *
from security import *
from search_tools import *
from warning_tools import *
from report_tools import *

import file_handler
import os
from colorama import init, Fore

init(autoreset=True)

def show_menu():
    os.system("cls")

    print(Fore.CYAN + "=" * 55)

    print(Fore.YELLOW + r"""
███╗   ██╗██╗  ██╗ ██████╗ ███╗   ███╗    █████╗ 
████╗  ██║██║  ██║██╔═══██╗████╗ ████║   ██╔══██╗
██╔██╗ ██║███████║██║   ██║██╔████╔██║   ╚█████╔╝
██║╚██╗██║██╔══██║██║   ██║██║╚██╔╝██║   ██╔══██╗
██║ ╚████║██║  ██║╚██████╔╝██║ ╚═╝ ██║██╗╚█████╔╝
╚═╝  ╚═══╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝ ╚════╝
""")

    print(Fore.MAGENTA + "                NHÓM 8")
    print(Fore.WHITE + "       QUAN LY MAT KHAU CA NHAN")
    print(Fore.CYAN + "=" * 55)

    print(Fore.GREEN + "1. Them tai khoan")
    print(Fore.GREEN + "2. Xem danh sach")
    print(Fore.GREEN + "3. Tim kiem")
    print(Fore.GREEN + "4. Tao mat khau")
    print(Fore.GREEN + "5. Kiem tra trung lap")
    print(Fore.GREEN + "6. Nhac doi mat khau")
    print(Fore.MAGENTA + "7. Xem password that")
    print(Fore.BLUE + "8. Xuat bao cao TXT")
    print(Fore.RED + "0. Thoat")

    print(Fore.CYAN + "=" * 55)

def pause():
    input("\nNhan Enter de tiep tuc...")

def main():
    accounts = file_handler.load_file()

    while True:
        show_menu()
        choice = input("Nhap lua chon: ").strip()

        if choice == "1":
            add_account(accounts)
            pause()

        elif choice == "2":
            show_accounts(accounts)
            pause()

        elif choice == "3":
            search_account(accounts)
            pause()

        elif choice == "4":
            generate_password()
            pause()

        elif choice == "5":
            duplicate_warning(accounts)
            pause()

        elif choice == "6":
            remind_change(accounts)
            pause()

        elif choice == "7":
            show_real_password(accounts)
            pause()

        elif choice == "8":
            export_txt(accounts)
            pause()

        elif choice == "0":
            file_handler.save_file(accounts)
            print("Da luu du lieu. Tam biet.")
            break

        else:
            print("Lua chon khong hop le!")
            pause()

if __name__ == "__main__":
    main()