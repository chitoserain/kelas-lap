from pathlib import Path

def hitung_ukuran_pathlib(path_folder):
    total_size = 0
    folder_path = Path(path_folder)
    
    # .rglob('*') secara otomatis menelusuri semua file dan sub-folder secara rekursif
    for item in folder_path.rglob('*'):
        # Pastikan itu adalah file (bukan folder) untuk menghindari error
        if item.is_file():
            try:
                total_size += item.stat().st_size
            except PermissionError:
                print(f"[Peringatan] Gagal membaca: {item}")
                
    return total_size

# --- EKSEKUSI PROGRAM ---
# target_folder = r"C:/Users/NamaUser/Documents/ContohFolder"
target_folder = r"D:\Projects\Python\kelas-lap\novia"
total_bytes = hitung_ukuran_pathlib(target_folder)
print(f"Total ukuran (Pathlib): {total_bytes} Bytes")