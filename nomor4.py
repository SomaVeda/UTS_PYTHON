jadwal = {
    "senin": ["Kewarganegaraan", "Bahasa Indonesia"],
    "selasa": ["Pemrograman Python", "Pendidikan Agama Islam"],
    "rabu": ["Teknik Digital", "Bahasa Indonesia"],
    "kamis": ["Pengantar Internet Of Things", "Pemrograman Python"],
    "jumat": ["Inovasi Dan Kreativitas"]
}

def jadwal_hari(hari):
    """Menampilkan daftar mata kuliah berdasarkan hari yang dimasukkan."""
    if hari in jadwal:
        print(f"Jadwal kuliah hari {hari}:")
        for matkul in jadwal[hari]:
            print("-", matkul)
    else:
        print("Hari tidak ditemukan dalam jadwal.")

hari_input = input("Masukkan hari: ")
jadwal_hari(hari_input)
