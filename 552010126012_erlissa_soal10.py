print("=== Program Kasir Sederhana ===")
print("Ketik 'selesai' pada nama barang untuk mengakhiri.\n")

nama_barang = []
harga_barang = []

while True:
    nama = input("Nama barang : ")

    if nama.lower() == "selesai":
        break

    harga = float(input("Harga       : "))

    nama_barang.append(nama)
    harga_barang.append(harga)
    print()

if len(nama_barang) == 0:
    print("\nTidak ada barang yang dibeli.")
else:
    total = sum(harga_barang)
    jumlah = len(nama_barang)

    harga_max = max(harga_barang)
    harga_min = min(harga_barang)
    barang_max = nama_barang[harga_barang.index(harga_max)]
    barang_min = nama_barang[harga_barang.index(harga_min)]

    print("\n" + "=" * 40)
    print("{:<4} {:<20} {:>12}".format("No", "Nama Barang", "Harga"))
    print("=" * 40)

    for i in range(jumlah):
        print("{:<4} {:<20} {:>12,.0f}".format(i + 1, nama_barang[i], harga_barang[i]))

    print("=" * 40)
    print("Jumlah barang   :", jumlah)
    print("Total harga     : Rp {:,.0f}".format(total))
    print("Barang termahal :", barang_max, "(Rp {:,.0f})".format(harga_max))
    print("Barang termurah :", barang_min, "(Rp {:,.0f})".format(harga_min))
