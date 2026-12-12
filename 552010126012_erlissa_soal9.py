data = []
jumlah = int(input("Jumlah mahasiswa : "))

for i in range(jumlah):
    nama = input("\nNama  : ")
    tugas = float(input("Tugas : "))
    uts = float(input("UTS   : "))
    uas = float(input("UAS   : "))
    data.append([nama, tugas, uts, uas])

print("\n" + "=" * 68)
print("{:<4} {:<18} {:>7} {:>7} {:>7} {:>8} {:>6}".format(
    "No", "Nama", "Tugas", "UTS", "UAS", "Akhir", "Grade"))
print("=" * 68)

for i in range(len(data)):
    nama, tugas, uts, uas = data[i]
    akhir = 0.3 * tugas + 0.3 * uts + 0.4 * uas

    if akhir >= 80:
        grade = "A"
    elif akhir >= 70:
        grade = "B"
    elif akhir >= 60:
        grade = "C"
    elif akhir >= 50:
        grade = "D"
    else:
        grade = "E"

    print("{:<4} {:<18} {:>7.1f} {:>7.1f} {:>7.1f} {:>8.2f} {:>6}".format(
        i + 1, nama, tugas, uts, uas, akhir, grade))

print("=" * 68)
