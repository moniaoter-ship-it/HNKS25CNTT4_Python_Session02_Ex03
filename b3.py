name = input("Nhap ten benh nhan: ")
age = int(input("Nhap tuoi benh nhan: "))

# Kiem tra du lieu loi
if name.strip() == "" or age < 0 or age > 150:
    print("LOI: Ten khong hop le hoac tuoi ko hop le!")

else:
    if age < 6:
        result = "UU TIEN: Benh nhi - Chuyen phong Nhi"

    elif age >= 80:
        result = "UU TIEN: Nguoi cao tuoi - Ho tro xe lan"

    else:
        result = "KHAM THUONG: Vui long lay so thu tu"

    # In phieu kham
    print("\n===== PHIEU KHAM BENH =====")
    print("Ho ten:", name)
    print("Tuoi:", age)
    print("Ket qua:", result)