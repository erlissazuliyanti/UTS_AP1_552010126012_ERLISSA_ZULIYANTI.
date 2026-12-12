if nilai < 0 or nilai > 100:
    print("Nilai tidak valid! Masukkan nilai antara 0 sampai 100.")
else:
    if nilai >= 85:
        grade = "A"
        keterangan = "Sangat Baik"
    elif nilai >= 70:
        grade = "B"
        keterangan = "Baik"
    elif nilai >= 55:
        grade = "C"
        keterangan = "Cukup Baik"
    elif nilai >= 40:
        grade = "D"
        keterangan = "Kurang"
    elif nilai <= 40:
        grade = "E"
        keterangan = "Kurang"

    print("\n=== Hasil ===")
    print("Nama       :", nama)
    print("NIM        :", nim)
    print("Nilai      :", nilai)
    print("Grade      :", grade)
    print("Keterangan :", keterangan)

    if nilai >= 55:
        print("Status     : LULUS")
    else:
        print("Status     : TIDAK LULUS")
