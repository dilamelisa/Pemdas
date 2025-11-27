nama = input("Masukan nama: ")
umur = int(input("Masukan umur: "))
status = input("Masukan status: ")

hasil = "Semoga SAMAWA dan Segera Memiliki Keturunan" if status == "Menikah" and umur >= 20 else "Segeralah Menikah"

print(hasil)