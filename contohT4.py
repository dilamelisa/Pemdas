list = [
    ("dila", "123"),
    ("amelisa", "1612"),
    ("itenas", "158")
]

print('===== LOGIN =====')
percobaan = 1
loginBerhasil = False

while percobaan <= 3:
    username = input("Username: ")
    password = input("Password: ")

    berhasil = False
    i = 0
    while i < len(list):
        if username == list[i][0] and password == list[i][1]:
            berhasil = True
        i = i + 1

    if berhasil:
        print("Login berhasil!\n")
        loginBerhasil = True
        break
    else:
        print("Username atau password salah! (Percobaan ke-", percobaan, ")")
        percobaan += 1

if not loginBerhasil:
    print("Akun Anda terblokir.")
    exit()

#Produksi sampah per orang per hari
anak = 0.3
remaja = 0.5
dewasa = 0.8
lansia = 0.6

# Komposisi jenis sampah
organik = 0.50
anorganik = 0.30
b3 = 0.05
lainnya = 0.15

# pengurangan kebiasaan daur ulang
tidakAda = 0
rendah = -0.10
sedang = -0.20
tinggi = -0.35

# ===== PROSES RUMAH TANGGA =====
n = int(input("jumlah rumah tangga: "))

i = 1
gabungan = 0

while i <= n:
    print("\n=== Rumah Tangga ke-", i, "===")
    nama = input("Nama kepala rumah tangga: ")
    anggota = int(input("Jumlah anggota rumah tangga: "))

    usia = ""
    while usia not in ["anak-anak", "remaja", "dewasa", "lansia"]:
        usia = input("Usia dominan (anak-anak/remaja/dewasa/lansia): ").lower()

    jenis = ""
    while jenis not in ["organik", "anorganik", "b3", "lainnya", "campuran"]:
        jenis = input("Jenis sampah (organik/anorganik/b3/lainnya/campuran): ").lower()

    kebiasaan = ""
    while kebiasaan not in ["tidak ada", "rendah", "sedang", "tinggi"]:
        kebiasaan = input("Kebiasaan daur ulang (tidak ada/rendah/sedang/tinggi): ").lower()

    if usia == "anak-anak":
        produksi = anak
    elif usia == "remaja":
        produksi = remaja
    elif usia == "dewasa":
        produksi = dewasa
    else:
        produksi = lansia

    totalSebelum = anggota * produksi

    if kebiasaan == "tidak ada":
        pengurang = tidakAda
    elif kebiasaan == "rendah":
        pengurang = rendah
    elif kebiasaan == "sedang":
        pengurang = sedang
    else:
        pengurang = tinggi

    total_sesudah = totalSebelum * (1 - pengurang)

    organik = total_sesudah * organik
    anorganik = total_sesudah * anorganik
    b3 = total_sesudah * b3
    lainnya = total_sesudah * lainnya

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

    # ===== TAMPILKAN HASIL LANGSUNG =====
    print("\n--- HASIL SAMPAH SETIAP RUMAH ---")
    print("Nama Kepala Rumah Tangga :", nama)
    print("Jumlah Anggota           :", anggota)
    print("Usia Dominan             :", usia)
    print("Total Sebelum Pengurangan:", int(totalSebelum), "kg")
    print("Total Sesudah Pengurangan:", int(total_sesudah), "kg")
    print("\nRincian Jenis Sampah:")
    print("\nRincian Jenis Sampah:")
    print("Organik   :", float(organik), "kg")
    print("Anorganik :", float(anorganik), "kg")
    print("B3        :", float(b3), "kg")
    print("Lainnya   :", float(lainnya), "kg")

    gabungan += total_sesudah
    i += 1

# ===== REKAP AKHIR =====
print("\n===== REKAP TOTAL =====")
print("Total gabungan sampah harian sesudah pengurangan:", round(gabungan, 2), "kg")
print("Program selesai. Terima kasih!")
