print("=== Deret Angka 1 sampai N ===")
n = int(input("Masukkan nilai N : "))

if n < 1:
    print("N harus lebih besar atau sama dengan 1.")
else:
    total = 0

    print("\nDeret angka:")
    for i in range(1, n + 1):
        print(i, end=" ")
        total += i

    print("\n\nJumlah total angka 1 sampai", n, "=", total)
