print("=== Pola Bintang Terbalik ===")
n = int(input("Masukkan nilai N : "))

print()
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
