strn1 = int(input("masukkan setoran minggu ke 1: "))
strn2 = int(input("masukkan setoran minggu ke 2: "))
strn3 = int(input("masukkan setoran minggu ke 3: "))

setoran = [strn1, strn2, strn3]
if min(setoran) <= 0:
    print("input tidak valid semua setoran harus lebih dari 0")
else:
    total = strn1 + strn2 + strn3
    print(f"Total setoran = {total}")
    if total < 300000:
        print("Kategori: Rendah")  
    elif total < 600000:
        print("Kategori: Sedang")
    else:
        print("Kategori: Tinggi")