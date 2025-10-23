def hitung_ongkir(berat_kg, kota, asuransi=False):
    tarif_dasar = {
        "solo": 10000,
        "bandung": 12000,
        "jakarta": 15000
    }

    if kota not in tarif_dasar:
        return "Kota tidak ditemukan."

    total = tarif_dasar[kota] + (2000 * berat_kg)
    if asuransi:
        total += 3000
    return total

print("Ongkir 2kg ke solo tanpa asuransi:", hitung_ongkir(2, "solo"))
print("Ongkir 3kg ke jakarta dengan asuransi:", hitung_ongkir(3, "jakarta", True))