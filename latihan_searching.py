# =========================================================
# BLOK 1: IMPORT LIBRARY (Panggil Alat jika dibutuhkan)
# =========================================================
# Untuk searching dasar, kita tidak butuh library eksternal. 
# Cukup pakai fungsi bawaan Python.


# =========================================================
# BLOK 2: DATASET (Siapkan Bahan Baku)
# =========================================================
# Data untuk Linear Search (Boleh acak)
data_acak = [80, 75, 95, 60, 88, 100]
angka_dicari_1 = 88

# Data untuk Binary Search (WAJIB BERURUTAN dari kecil ke besar)
data_urut = [60, 75, 80, 88, 95, 100]
angka_dicari_2 = 95


# =========================================================
# BLOK 3: MODEL / FUNGSI ALGORITMA (Proses Logika)
# =========================================================

# Fungsi 1: Linear Search
def linear_search(kumpulan_data, target):
    # Loop untuk mengecek satu per satu dari indeks 0 sampai akhir
    for indeks in range(len(kumpulan_data)):
        if kumpulan_data[indeks] == target:
            return indeks  # Ketemu! Kembalikan posisi indeksnya
    return -1  # Jika sampai akhir tidak ketemu

# Fungsi 2: Binary Search
def binary_search(kumpulan_data, target):
    kiri = 0
    kanan = len(kumpulan_data) - 1
    
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2  # Cari titik tengahnya
        
        if kumpulan_data[tengah] == target:
            return tengah  # Ketemu di tengah!
        elif kumpulan_data[tengah] < target:
            kiri = tengah + 1  # Buang bagian kiri, fokus ke kanan
        else:
            kanan = tengah - 1  # Buang bagian kanan, fokus ke kiri
            
    return -1  # Jika tidak ketemu


# =========================================================
# BLOK 4: PREDIKSI & OUTPUT (Jalankan dan Tampilkan Hasil)
# =========================================================

# Jalankan Linear Search
hasil_linear = linear_search(data_acak, angka_dicari_1)
print("=== HASIL LINEAR SEARCH ===")
print(f"Mencari angka {angka_dicari_1} di data acak: {data_acak}")
print(f"Ditemukan pada indeks/posisi: {hasil_linear}\n")

# Jalankan Binary Search
hasil_binary = binary_search(data_urut, angka_dicari_2)
print("=== HASIL BINARY SEARCH ===")
print(f"Mencari angka {angka_dicari_2} di data urut: {data_urut}")
print(f"Ditemukan pada indeks/posisi: {hasil_binary}")