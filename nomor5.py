import os
import csv
import json
import logging

logging.basicConfig(
    filename="data/log_uts.txt",  # file log akan tersimpan di folder data
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Program dimulai...")

#Membuat folder data
os.makedirs("data", exist_ok=True)

#Menulis CSV data/presensi.csv
try:
    with open("data/presensi.csv", mode="w", newline="") as file_csv:
        writer = csv.writer(file_csv)
        writer.writerow(["nim", "nama", "hadir_uts"])
        writer.writerow(["230103173", "Nabil", 1])
        writer.writerow(["230103174", "Eren", 0])
        writer.writerow(["230103175", "Echa", 1])
    logging.info("File CSV berhasil dibuat dan ditulis.")
except Exception as e:
    logging.error(f"Gagal menulis file CSV: {e}")
    print("Terjadi kesalahan saat menulis file CSV.")

#Membaca kembali CSV, hitung total dan persentase hadir
try:
    with open("data/presensi.csv", mode="r") as file_csv:
        reader = csv.DictReader(file_csv)
        data = list(reader)
        total = len(data)
        hadir = sum(int(row["hadir_uts"]) for row in data)
        persentase = (hadir / total) * 100

    #Simpan ke JSON data/ringkasan.json
    ringkasan = {
        "total_mahasiswa": total,
        "jumlah_hadir": hadir,
        "persentase_hadir": f"{persentase:.2f}%"
    }

    with open("data/ringkasan.json", mode="w") as file_json:
        json.dump(ringkasan, file_json, indent=4)
    logging.info("File JSON berhasil dibuat.")
    print("Ringkasan berhasil disimpan ke data/ringkasan.json")

except Exception as e:
    logging.error(f"Gagal membaca/menulis file: {e}")
    print("Terjadi kesalahan saat membaca atau menulis file")
