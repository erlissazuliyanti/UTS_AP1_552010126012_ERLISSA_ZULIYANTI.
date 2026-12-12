print("=== Input Nilai dengan Validasi ===")

nilai = float(input("Masukkan nilai (0-100) : "))

while nilai < 0 or nilai > 100:
    print("Kesalahan: nilai tidak valid!")
    nilai = float(input("Masukkan nilai (0-100) : "))

print("\nNilai yang Anda masukkan valid:", nilai)
