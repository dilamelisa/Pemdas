print("=== Aplikasi Kasir ===")

total_harga = 0
nomor_barang = 1

while True:
    print(f"\nBarang ke-{nomor_barang}")
    nama_barang = input("Nama barang     : ")
    harga = float(input("Harga satuan    : "))
    jumlah = int(input("Jumlah dibeli   : "))
    subtotal = harga * jumlah
    total_harga += subtotal
    print(f"Subtotal {nama_barang} : Rp{subtotal:,.2f}")

    # Tanya apakah mau tambah barang lagi
    lagi = input("Tambah barang lagi? (y/t): ").lower()
    if lagi != 'y':
        break

    nomor_barang += 1

# Total pembayaran
print("\n=== TOTAL PEMBAYARAN ===")
print(f"Total seluruhnya : Rp{total_harga:,.2f}")

# Input pembayaran
bayar = float(input("Jumlah uang dibayar : Rp"))
kembalian = bayar - total_harga

# Hasil
if kembalian < 0:
    print("Uang Anda tidak cukup.")
else:
    print(f"Kembalian : Rp{kembalian:,.2f}")
