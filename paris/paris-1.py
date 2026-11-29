def hitung_belanja():
    harga_barang = 0
    while True:
        try:
            print(" ")
            print("=" * 40)
            print("KALKULATOR SEDERHANA")
            print("=" * 40)
            print("Masukkan Harga Barang")
            print("Masukkan Angka 0 Untuk Menyelesaikan")
            print(f"Total Belanja Sekarang: Rp.{harga_barang:,.2f}")
            print(" ")
            barang = int(input("Masukkan Harga Barang: "))
            if barang > 0:
                harga_barang += barang
                print("=" * 40)
                print(f"Telah Ditambahkan ke Total Belanja: Rp.{barang:,.2f}")
                print("=" * 40)
                continue
            elif barang == 0:
                break
            elif barang < 0:
                print("Harga Barang Tidak Boleh Minus")
                continue
        except ValueError:
            print("Masukkan angka yang valid")
    if harga_barang >= 200000:
        diskon = harga_barang * 15/100
        barang_sebelum_vat = harga_barang - diskon
        vat = barang_sebelum_vat * 11/100
        total_bayar = barang_sebelum_vat + vat
        print("\n","=" * 40)
        print(f"Harga barang: Rp.{harga_barang:,.2f}")
        print(f"Potongan Harga: Rp.{diskon:,.2f}")
        print(f"PPN: Rp.{vat:,.2f}")
        print(f"Total Bayar: Rp.{total_bayar:,.2f}")
        print("=" * 40)
    elif harga_barang >= 100000:
        diskon = harga_barang * 10/100
        barang_sebelum_vat = harga_barang - diskon
        vat = barang_sebelum_vat * 11/100
        total_bayar = barang_sebelum_vat + vat
        print("\n","=" * 40)
        print(f"Harga barang: Rp.{harga_barang:,.2f}")
        print(f"Potongan Harga: Rp.{diskon:,.2f}")
        print(f"PPN: Rp.{vat:,.2f}")
        print(f"Total Bayar: Rp.{total_bayar:,.2f}")
        print("=" * 40)
    else:
        diskon = 0
        barang_sebelum_vat = harga_barang - diskon
        vat = barang_sebelum_vat * 11/100
        total_bayar = barang_sebelum_vat + vat
        print("")
        print("=" * 40)
        print(f"Harga barang: Rp.{harga_barang:,.2f}")
        print(f"Potongan Harga: Rp.{diskon:,.2f}")
        print(f"PPN: Rp.{vat:,.2f}")
        print(f"Total Bayar: Rp.{total_bayar:,.2f}")
        print("=" * 40)
hitung_belanja()