akun_list = [
    ("dila", "123"),
    ("amelisa", "1612"),
    ("itenas", "158")
]

print("===== LOGIN =====")

percobaan = 0
loginBerhasil = False

while percobaan < 3 and loginBerhasil == False:
    username = input("Username: ")
    password = input("Password: ")

    i = 0
    berhasil = False
    while i < len(akun_list):
        if username == akun_list[i][0] and password == akun_list[i][1]:
            cocok = True
        i = i + 1

    if cocok == True:
        print("Login berhasil!\n")
        loginBerhasil = True
    else:
        percobaan = percobaan + 1
        print("Login gagal! Percobaan ke-", percobaan)

if loginBerhasil == False:
    print("Akun diblokir!.")
    exit()

# produksi sampah per hari per orang
produksi_anak = 0.3
produksi_remaja = 0.5
produksi_dewasa = 0.8
produksi_lansia = 0.6

# jenis sampah
komposisi_organik = 0.50
komposisi_anorganik = 0.30
komposisi_b3 = 0.05
komposisi_lainnya = 0.15

# pengurangan kebiasaan daur ulang sampah
pengurang_tidak_ada = 0
pengurang_rendah = 0.10
pengurang_sedang = 0.20
pengurang_tinggi = 0.35

n = int(input("Jumlah rumah tangga yang ingin diproses: "))

i = 1
total_gabungan = 0

while i <= n:
    print("\n=== Rumah Tangga ke-", i, "===")
    nama = input("Nama kepala rumah tangga: ")
    anggota = int(input("Jumlah anggota rumah tangga: "))

    usia = ""
    while usia != "anak-anak" and usia != "remaja" and usia != "dewasa" and usia != "lansia":
        usia = input("Usia dominan (anak-anak/remaja/dewasa/lansia): ").lower()

    jenis = ""
    while jenis != "organik" and jenis != "anorganik" and jenis != "b3" and jenis != "lainnya" and jenis != "campuran":
        jenis = input("Jenis sampah (organik/anorganik/b3/lainnya/campuran): ").lower()

    kebiasaan = ""
    while kebiasaan != "tidak ada" and kebiasaan != "rendah" and kebiasaan != "sedang" and kebiasaan != "tinggi":
        kebiasaan = input("Kebiasaan daur ulang (tidak ada/rendah/sedang/tinggi): ").lower()

    # produksi per orang
    if usia == "anak-anak":
        produksi = produksi_anak
    elif usia == "remaja":
        produksi = produksi_remaja
    elif usia == "dewasa":
        produksi = produksi_dewasa
    else:
        produksi = produksi_lansia

    # sebelum pengurangan
    total_sebelum = anggota * produksi

    # pengurang kebiasaan
    if kebiasaan == "tidak ada":
        pengurang = pengurang_tidak_ada
    elif kebiasaan == "rendah":
        pengurang = pengurang_rendah
    elif kebiasaan == "sedang":
        pengurang = pengurang_sedang
    else:
        pengurang = pengurang_tinggi

    # total sesudah pengurangan
    total_sesudah = total_sebelum * (1 - pengurang)

    # rincian komposisi
    organik = total_sesudah * komposisi_organik
    anorganik = total_sesudah * komposisi_anorganik
    b3 = total_sesudah * komposisi_b3
    lainnya = total_sesudah * komposisi_lainnya

    # rekomendasi langsung
    if jenis == "organik":
        rekomendasi = "Sebaiknya lakukan kompos untuk mengurangi sampah organik."
    elif jenis == "anorganik":
        rekomendasi = "Pisahkan plastik dan logam untuk daur ulang."
    elif jenis == "b3":
        rekomendasi = "Pisahkan limbah B3 dan buang ke tempat khusus."
    elif jenis == "campuran":
        rekomendasi = "Lakukan pemilahan agar pengelolaan lebih efisien."
    else:
        rekomendasi = "Pertahankan kebiasaan baik dalam memilah sampah."

    print("\n--- HASIL SAMPAH PADA SETIAP RUMAH ---")
    print("Nama Kepala Rumah Tangga :", nama)
    print("Jumlah Anggota           :", anggota)
    print("Usia Dominan             :", usia)
    print("Total Sebelum Pengurangan:", round(total_sebelum, 2), "kg")
    print("Total Sesudah Pengurangan:", round(total_sesudah, 2), "kg")
    print("\nRincian Jenis Sampah:")
    print("Organik   :", round(organik, 2), "kg")
    print("Anorganik :", round(anorganik, 2), "kg")
    print("B3        :", round(b3, 2), "kg")
    print("Lainnya   :", round(lainnya, 2), "kg")
    print("Rekomendasi:", rekomendasi)

    total_gabungan = total_gabungan + total_sesudah

    i = i + 1 

print("\n===== TOTAL =====")
print("Total gabungan sampah harian:", round(total_gabungan, 2), "kg")
