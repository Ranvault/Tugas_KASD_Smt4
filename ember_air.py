# =========================================================
# BLOK 1: IMPORT LIBRARY (Panggil Alat)
# =========================================================
from collections import deque  # deque digunakan untuk antrean (queue) pada BFS

# =========================================================
# BLOK 2: DATASET / KONFIGURASI (Siapkan Kondisi Awal & Target)
# =========================================================
KAPASITAS_4L = 4
KAPASITAS_3L = 3
TARGET = 2

# Status awal kedua ember: (0 liter di ember 4L, 0 liter di ember 3L)
kondisi_awal = (0, 0) 

# =========================================================
# BLOK 3: MODEL / FUNGSI ALGORITMA (Logika BFS)
# =========================================================
def selesaikan_ember_air(awal, target):
    # Antrean untuk menyimpan jalur langkah [(ember_4L, ember_3L), [list_langkah_sebelumnya]]
    antrean = deque([(awal, [])])
    
    # Set untuk mencatat kondisi yang sudah pernah dicoba agar tidak looping selamanya
    sudah_dicoba = set([awal])

    while antrean:
        (e4, e3), langkah_langkah = antrean.popleft()

        # JIKA TARGET TERPADU (salah satu ember berisi 2 liter), kembalikan jalur jawabannya
        if e4 == target or e3 == target:
            return langkah_langkah + [(e4, e3)]

        # Daftar semua aksi legal/kemungkinan yang bisa dilakukan manusia:
        kemungkinan_aksi = [
            ((KAPASITAS_4L, e3), "Isi penuh ember 4L"),
            ((e4, KAPASITAS_3L), "Isi penuh ember 3L"),
            ((0, e3), "Kosongkan ember 4L"),
            ((e4, 0), "Kosongkan ember 3L"),
            # Tuang 3L ke 4L sampai penuh atau habis
            ((min(KAPASITAS_4L, e4 + e3), e3 - (min(KAPASITAS_4L, e4 + e3) - e4)), "Tuang dari 3L ke 4L"),
            # Tuang 4L ke 3L sampai penuh atau habis
            ((e4 - (min(KAPASITAS_3L, e4 + e3) - e3), min(KAPASITAS_3L, e4 + e3)), "Tuang dari 4L ke 3L")
        ]

        # Cek satu per satu aksi di atas
        for kondisi_baru, nama_aksi in kemungkinan_aksi:
            if kondisi_baru not in sudah_dicoba:
                sudah_dicoba.add(kondisi_baru)
                # Masukkan ke antrean beserta catatan langkahnya
                antrean.append((kondisi_baru, langkah_langkah + [(e4, e3, nama_aksi)]))

    return None

# =========================================================
# BLOK 4: PREDIKSI & OUTPUT (Jalankan dan Tampilkan Solusi)
# =========================================================
solusi = selesaikan_ember_air(kondisi_awal, TARGET)

if solusi:
    print("=== LANGKAH-LANGKAH SOLUSI EMBER AIR ===")
    for i, langkah in enumerate(solusi[:-1]):
        print(f"Langkah {i+1}: {langkah[2]} -> Kondisi saat ini (Ember 4L: {solusi[i+1][0]}L, Ember 3L: {solusi[i+1][1]}L)")
    print("\nBERHASIL! Salah satu ember sudah terisi tepat 2 liter.")
else:
    print("Tidak ada solusi yang ditemukan.")