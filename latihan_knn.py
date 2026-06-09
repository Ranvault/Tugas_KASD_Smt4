# =========================================================
# BLOK 1: IMPORT LIBRARY (Panggil Alat)
# =========================================================
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# =========================================================
# BLOK 2: DATASET (Siapkan Bahan Baku)
# =========================================================
X_train = [[3.8, 95], [3.6, 90], [2.5, 60], [2.8, 70], [3.2, 85]]
y_train = [1, 1, 0, 0, 1]

X_test = [[3.7, 92], [2.6, 65]]
y_beneran = [1, 0] 

# =========================================================
# BLOK 3: MODEL & TRAINING (Proses Memasak/Belajar)
# =========================================================
model = KNeighborsClassifier(n_neighbors=3) # <--- Pilih algoritmanya
model.fit(X_train, y_train)                  # <--- Perintah belajar (FIT)

# =========================================================
# BLOK 4: PREDIKSI & OUTPUT (Sajikan Hasilnya)
# =========================================================
y_prediksi = model.predict(X_test)           # <--- Perintah menebak (PREDICT)
skor_akurasi = accuracy_score(y_beneran, y_prediksi)

print(f"Hasil Tebakan AI: {y_prediksi}")
print(f"Akurasi: {skor_akurasi * 100}%")