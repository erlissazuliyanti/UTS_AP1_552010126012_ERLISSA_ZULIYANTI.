import math

# Input jari-jari
r = float(input("Masukkan jari-jari lingkaran: "))

# Operasi aritmatika
luas = math.pi * r ** 2
keliling = 2 * math.pi * r

# Output
print("\n--- Hasil ---")
print(f"Jari-jari : {r}")
print(f"Luas      : {luas:.2f}")
print(f"Keliling  : {keliling:.2f}")
