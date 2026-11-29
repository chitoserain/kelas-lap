
def hitung_belanja():
    # Input harga barang
    harga = int(input("Masukkan total belanja: Rp"))

    # Menentukan diskon
    if harga > 200000:
        diskon = 0.15
    elif harga > 100000:
        diskon = 0.10
    else:
        diskon = 0

    # Menghitung harga setelah diskon
    potongan = harga * diskon
    harga_diskon = harga - potongan

    # Menghitung PPN 11%
    ppn = harga_diskon * 0.11

    # Menghitung total pembayaran
    total_bayar = harga_diskon + ppn

    # Menampilkan hasil
    print("\n===== STRUK PEMBELIAN =====")
    print(f"Harga Awal       : Rp{harga:,.0f}")
    print(f"Diskon           : {diskon * 100:.0f}%")
    print(f"Potongan Harga   : Rp{potongan:,.0f}")
    print(f"Harga Setelah Diskon: Rp{harga_diskon:,.0f}")
    print(f"PPN 11%          : Rp{ppn:,.0f}")
    print("---------------------------")
    print(f"Total Bayar      : Rp{total_bayar:,.0f}")


# Menjalankan program
hitung_belanja()
