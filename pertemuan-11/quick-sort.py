def quick_sort(data):
    if len(data) <= 1:
        return data

    # Memilih pivot
    pivot = data[len(data) // 2]

    # Devide: memecah list menjadi 3 bagian
    kiri = [x for x in data if x < pivot] # urutkan terkecil
    tengah = [x for x in data if x == pivot]
    kanan = [x for x in data if x > pivot] # urutkan terbesar

    # Conquer : urutkan sub-bagian dan gabungkan
    return quick_sort(kiri) + tengah + quick_sort(kanan)

def main():
    angka = [62, 34, 25, 12, 22, 11, 90]
    
    print(f'Data Awal: {angka}')

    data_terurut = quick_sort(angka)

    print(f'Data Terurut (Quick Sort): {data_terurut}')

if __name__ == '__main__':
    main()
