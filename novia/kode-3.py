# Representasi struktur folder dan file menggunakan nested dictionary
file_system = {
    "root": {
        "documents": {
            "resume.pdf": "Data pribadi",
            "finance": {
                "tax_2025.xlsx": "Laporan pajak",
                "budget.txt": "Anggaran bulanan penting",
            },
        },
        "photos": {
            "vacation.jpg": "Foto pantai", 
            "cat.png": "Foto kucing"
        },
        "notes.txt": "Daftar belanja harian"
    }
}

def cari_file(current_dir, target_file, path_saat_ini="root"):
    """
    Fungsi rekursif untuk menelusuri folder bersarang dan mencari file tertentu.
    """
    # Melakukan iterasi pada setiap item di dalam direktori saat ini
    for nama, isi in current_dir.items():
        path_lengkap = f"{path_saat_ini}/{nama}"

        # Jika isi berupa dictionary, berarti itu adalah folder (sub-folder)
        if isinstance(isi, dict):
            # RECURSIVE STEP: Panggil fungsi ini lagi untuk masuk ke sub-folder
            hasil = cari_file(isi, target_file, path_lengkap)
            if hasil:  # Jika file ditemukan di dalam sub-folder, kembalikan hasilnya
                return hasil

        # Jika isi BUKAN dictionary, berarti itu adalah file
        elif nama == target_file:
            # BASE CASE: File target ditemukan!
            return f"[sukses] File '{target_file}' ditemukan di path: {path_lengkap}"

    # Jika loop selesai dan tidak ketemu di cabang ini
    return None

# --- SIMULASI PENCARIAN ---
target = "budget.txt"
print(f"Mencari file '{target}' di dalam sistem...")

hasil_pencarian = cari_file(file_system, target)
print(hasil_pencarian)