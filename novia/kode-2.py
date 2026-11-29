# Representasi struktur folder bersarang (dictionary di dalam dictionary)
# Key = Nama file atau folder, Value = Ukuran file (integer) atau sub-folder (dict)
folder_struktur = {
    "root": {
        "index.html": 15,
        "assets": {
            "style.css": 25,
            "script.js": 40,
            "images": {
                "logo.png": 120,
                "banner.jpg": 300
            }
        },
        "README.md": 5
    }
}

def hitung_total_ukuran(current_dir):
    """
    Fungsi rekursif untuk menghitung total ukuran file di dalam folder bersarang.
    """
    total_size = 0
  
    # Iterasi setiap item di dalam direktori saat ini
    for nama, isi in current_dir.items():
      
        # --- RECURSIVE STEP ---
        # Jika 'isi' berupa dictionary, berarti itu adalah sub-folder.
        # Panggil kembali fungsi ini untuk masuk ke dalam sub-folder.
        if isinstance(isi, dict):
            total_size += hitung_total_ukuran(isi)

        # --- BASE CASE ---
        # Jika 'isi' bukan dictionary (melainkan angka/integer), berarti itu adalah file.
        # Tambahkan ukurannya langsung ke total akumulasi.
        else:
            total_size += isi
          
    return total_size

# --- EKSEKUSI PROGRAM ---
total_kb = hitung_total_ukuran(folder_struktur)
print(f"Total ukuran seluruh file dalam folder: {total_kb} KB")