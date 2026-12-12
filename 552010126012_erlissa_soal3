print("=== Cek Kelayakan Donor Darah ===")
nama = input("Nama                        : ")
umur = int(input("Umur (tahun)               : "))
berat = float(input("Berat badan (kg)           : "))
hb = float(input("Hemoglobin (g/dL)          : "))
sistol = int(input("Tekanan darah atas (sistol): "))
diastol = int(input("Tekanan darah bawah (diastol): "))
hari_donor = int(input("Hari sejak donor terakhir   : "))
sakit = input("Sedang sakit? (ya/tidak)    : ").lower() == "ya"

# Syarat-syarat (operator relasional)
umur_ok = umur >= 17 and umur <= 60
berat_ok = berat >= 45
hb_ok = hb >= 12.5 and hb <= 17
tensi_ok = (sistol >= 90 and sistol <= 160) and (diastol >= 60 and diastol <= 100)
jeda_ok = hari_donor >= 60

# Gabungan syarat (operator logika)
layak = umur_ok and berat_ok and hb_ok and tensi_ok and jeda_ok and not sakit

print("\n=== Hasil Pemeriksaan ===")
if layak:
    print(nama, "LAYAK menjadi donor darah.")
else:
    print(nama, "TIDAK LAYAK menjadi donor darah.")
    if not umur_ok:
        print("- Umur harus 17-60 tahun")
    if not berat_ok:
        print("- Berat badan minimal 45 kg")
    if not hb_ok:
        print("- Hemoglobin harus 12,5-17 g/dL")
    if not tensi_ok:
        print("- Tekanan darah di luar batas normal")
    if not jeda_ok:
        print("- Jarak donor terakhir minimal 60 hari")
    if sakit:
        print("- Sedang dalam kondisi sakit")
