from account_manager import *
from security import *
from search_tools import *
from warning_tools import *
from file_handler import *

def show_menu():
    print("\n===== QUAN LY MAT KHAU =====")
    print("1. Them tai khoan")
    print("2. Xem danh sach")
    print("3. Tim kiem")
    print("4. Tao mat khau")
    print("5. Canh bao trung lap")
    print("6. Nhac doi mat khau")
    print("0. Thoat")

def main():
    while True:
        show_menu()
        choice = input("Chon chuc nang: ")

        if choice == "1":
            print("Them tai khoan")
        elif choice == "2":
            print("Xem danh sach")
        elif choice == "3":
            print("Tim kiem")
        elif choice == "4":
            print("Tao mat khau")
        elif choice == "5":
            print("Canh bao trung lap")
        elif choice == "6":
            print("Nhac doi mat khau")
        elif choice == "0":
            print("Tam biet")
            break
        else:
            print("Lua chon khong hop le")

main()