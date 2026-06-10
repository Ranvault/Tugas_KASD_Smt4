# =========================================================
# BLOK 1: IMPORT LIBRARY
# =========================================================
# Kita gunakan library bawaan untuk mensimulasikan waktu pengiriman data
from datetime import datetime

# =========================================================
# BLOK 2: DATASET (Simulasi Database Operasional / OLTP Kasir)
# =========================================================
# Ini adalah data mentah transaksi harian dari mesin kasir cabang.
# Perhatikan: Datanya berantakan karena kasir tiap cabang nulisnya beda-beda!
oltp_kasir_cabang = [
    {"id_transaksi": 101, "produk": "kopi susu", "gender_pembeli": "pria", "total": 20000},
    {"id_transaksi": 102, "produk": "KOPI SUSU", "gender_pembeli": "W", "total": 20000},
    {"id_transaksi": 103, "produk": "Kopi Susu ", "gender_pembeli": "L", "total": 20000},
    {"id_transaksi": 104, "produk": "Matcha Latte", "gender_pembeli": "Wanita", "total": 25000}
]

# Ini adalah "Gudang Data" pusat kita yang awalnya masih kosong
data_warehouse_pusat = []

# =========================================================
# BLOK 3: MODEL / PROSES LOGIKA (Fungsi ETL)
# =========================================================
def jalankan_proses_etl(database_sumber):
    print(f"[{datetime.now()}] Memulai proses ETL malam hari...")
    
    for transaksi in database_sumber:
        # 1. EXTRACT: Mengambil data mentah dari kasir cabang
        produk_mentah = transaksi["produk"]
        gender_mentah = transaksi["gender_pembeli"]
        nominal = transaksi["total"]
        
        # 2. TRANSFORM: Membersihkan & menyamakan format data agar rapi
        # Nama produk diseragamkan jadi HURUF BESAR semua dan dihapus spasi ga penting
        produk_bersih = produk_mentah.upper().strip()
        
        # Gender diseragamkan menjadi hanya 'L' atau 'P'
        if gender_mentah.lower() in ["pria", "l"]:
            gender_bersih = "L"
        elif gender_mentah.lower() in ["wanita", "w"]:
            gender_bersih = "P"
        else:
            gender_bersih = "TIDAK DIKETAHUI"
            
        # 3. LOAD: Menyusun data baru yang sudah bersih untuk dimasukkan ke Warehouse
        data_siap_analisis = {
            "produk": produk_bersih,
            "gender": gender_bersih,
            "pendapatan": nominal
        }
        
        # Masukkan ke dalam Gudang Data Pusat
        data_warehouse_pusat.append(data_siap_analisis)
        
    print(f"[{datetime.now()}] Proses ETL Selesai. Data berhasil disimpan di Warehouse.\n")

# =========================================================
# BLOK 4: OUTPUT & ANALISIS (Sajian Data untuk CEO)
# =========================================================
# Langkah Ahad: Jalankan pipa ETL untuk memindahkan data
jalankan_proses_etl(oltp_kasir_cabang)

print("=== ISI DATA WAREHOUSE PUSAT (SUDAH BERSIH) ===")
for baris in data_warehouse_pusat:
    print(baris)

print("\n=== DASHBOARD ANALISIS CEO ===")
# Sekarang CEO bisa menghitung total penjualan "KOPI SUSU" dengan sangat mudah 
# karena namanya sudah bersih dan seragam di Warehouse
total_kopi_susu = sum(item["pendapatan"] for item in data_warehouse_pusat if item["produk"] == "KOPI SUSU")
print(f"Total Pendapatan Nasional dari Kopi Susu: Rp {total_kopi_susu}")