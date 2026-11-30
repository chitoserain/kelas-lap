def bubble_sort(data):
    n = len(data)
    langkah = 0 # variable untuk menghitung jumlah perbandingan

    # loop untuk setiap fase pengurutan
    for i in range(n):
        # loop untuk membandingkan elemen bersebelahan
        for j in range(0, n - i - 1):
            langkah += 1

            if data[j] > data[j + 1]:
                # proses tukar posisi
                data[j], data[j + 1] = data[j + 1], data[j]

    return data, langkah

def main():
    angka = [62, 34, 25, 12, 22, 11, 90]

    print(f'Data Awal: {angka}')

    data_terurut, total_langkah = bubble_sort(angka)

    print(f'Data Terurut (Bubble Sort): {data_terurut}')
    print(f'Total Perbandingan: {total_langkah} langkah')

    # 21 langkah n = 7 element => 0,1,2,3,4,5,6 => 0+1+2+3+4+5+6 = 21

if __name__ == '__main__':
    main()
