print("=== Pengolahan Data List ===")

angka = []

for i in range(5):
    nilai = float(input("Masukkan angka ke-" + str(i + 1) + " : "))
    angka.append(nilai)

maksimum = max(angka)
minimum = min(angka)
rata_rata = sum(angka) / len(angka)

print("\n=== Hasil ===")
print("Isi list      :", angka)
print("Nilai maksimum:", maksimum)
print("Nilai minimum :", minimum)
print("Rata-rata     :", rata_rata)
