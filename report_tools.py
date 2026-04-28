from security import decrypt_password

def export_txt(accounts):
    with open("bao_cao_tai_khoan.txt", "w", encoding="utf-8") as f:
        f.write("BAO CAO TAI KHOAN\n")
        f.write("=" * 50 + "\n")

        for i, acc in enumerate(accounts, 1):
            pw = decrypt_password(acc["password"])
            date = acc.get("created_date", "Khong co")

            f.write(f"{i}. Website : {acc['site']}\n")
            f.write(f"   Username: {acc['username']}\n")
            f.write(f"   Password: {pw}\n")
            f.write(f"   Ngay tao: {date}\n")
            f.write("-" * 50 + "\n")

    print("Da xuat file bao_cao_tai_khoan.txt")