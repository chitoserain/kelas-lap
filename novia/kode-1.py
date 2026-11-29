tingkat_stack = 0

def fungsi_rekursif_stack(n):
    global tingkat_stack

    # Membuat indentasi agar terlihat bentuk tumpukan (stack)
    indent = "    " * tingkat_stack
    print(
        f"{indent}[MASUK MEMORI] Memanggil fungsi_rekursif_stack({n}) - Kedalaman stack: {tingkat_stack + 1}"
    )

    # BASE CASE: Berhenti saat n mencapai 0 (setelah 4 kali pemanggilan dari angka 4)
    if n == 0:
        print(f"{indent}---> BASE CASE TERCAPAI pada n = 0. Mulai kembali!")
        return 0

    # Naikkan tingkat stack karena fungsi memanggil dirinya sendiri
    tingkat_stack += 1
    # RECURSIVE STEP: Memanggil fungsi berikutnya
    hasil_lanjutan = fungsi_rekursif_stack(n - 1)

    # Setelah base case tercapai, fungsi mulai keluar (unwinding stack) dari yang paling dalam
    tingkat_stack -= 1
    print(
        f"{indent}[KELUAR MEMORI] Menyelesaikan fungsi({n}) dengan hasil lanjutan: {hasil_lanjutan}"
    )
    return n + hasil_lanjutan


# Menjalankan fungsi dengan nilai awal 4 (artinya akan memanggil 4 kali sebelum n=0)
print("=== PROSES DIMULAI ===")
total_hasil = fungsi_rekursif_stack(4)
print("=== PROSES SELESAI ===")
print(f"Hasil Akhir: {total_hasil}")