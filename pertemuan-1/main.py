# nama = input("Nama kamu: ")
# tahun_lahir = int(input("Tahun lahir: "))
# umur = 2026 - tahun_lahir

# print(f"Halo {nama.upper()}, umur kamu {umur} tahun!")

# Variable
# namaDepan = "Budi"
# namaBelakang = "Susanto"
# nama = namaDepan + " " + namaBelakang
# umur = 22
# hobi = "Berenang"
# print("Biodata\n", nama, "\n", umur, "\n", hobi)

# Operator
# bilangan1 = 15
# bilangan2 = 5
# hasil = bilangan1 % bilangan2
# print("Sisa bagi dari bilangan ", bilangan1, " dan ", bilangan2, " adalah ", hasil)

# bilangan3 = 8
# bilangan4 = 2
# hasilPangkat = bilangan3 ** bilangan4
# print(hasilPangkat)

# hari_ini = input("Hari: ")

# match hari_ini:
#     case "Senin" | "Selasa" | "Rabu" | "Kamis" | "Jumat":
#         print("Saya akan kuliah")
#     case "Sabtu":
#         print("Saya akan mengerjakan tugas")
#     case "Minggu":
#         print("Saya akan libur")
#     case _:
#         print("Hari tidak valid")

# hari_ini = input("Hari: ")

# if(hari_ini == "Senin" | hari_ini == "Selasa" | hari_ini == "Rabu" | hari_ini == "Kamis" | hari_ini == "Jumat"):
#     print("Saya akan kuliah")
# elif(hari_ini == "Sabtu"):
#     print("Saya akan kuliah")
# elif(hari_ini == "Minggu"):
#     print("Saya akan libur")
# else:
#     print("Hari tidak valid")

nilai = int(input("Nilai: "))
# hasil = "Lulus" if nilai >= 60 else "Tidak Lulus"
hasil = "Tidak Lulus" if nilai <= 60 else "Lulus"
print(hasil)  # Output: Lulusw