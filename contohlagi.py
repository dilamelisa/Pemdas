# Program rekomendasi asupan air harian (Indonesia)

def compute_water(age, gender, activity, condition):
    """
    age: int/float (tahun)
    gender: 'L'/'P' atau 'laki'/'perempuan'
    activity: 'sedentari','ringan','sedang','berat','atlet'
    condition: 'tidak','hamil','menyusui','demam','infeksi','penyakit ginjal','penyakit jantung'
    Returns: (message, total_liter or None)
    """
    # Validasi usia
    try:
        age = float(age)
    except:
        return ("Error: usia harus berupa angka.", None)
    if age < 0:
        return ("Error: usia tidak boleh negatif.", None)
    
    # Normalisasi gender
    g = str(gender).strip().lower()
    if g in ['l','laki','laki-laki','male','m']:
        gender_key = 'laki-laki'
    elif g in ['p','perempuan','female','f']:
        gender_key = 'perempuan'
    else:
        return ("Error: jenis kelamin tidak valid. Gunakan 'L' untuk laki-laki atau 'P' untuk perempuan.", None)
    
    # Normalisasi aktivitas dan peta penambahannya (liter)
    a = str(activity).strip().lower()
    activity_map = {
        'sedentari': 0.0,
        'ringan': 0.3,
        'sedang': 0.5,
        'berat': 0.8,
        'atlet': 1.0
    }
    if a not in activity_map:
        return ("Error: tingkat aktivitas tidak valid. Pilihan: sedentari, ringan, sedang, berat, atlet.", None)
    activity_add = activity_map[a]
    
    # Normalisasi kondisi kesehatan dan penyesuaian (liter)
    c = str(condition).strip().lower()
    condition_map = {
        'tidak': 0.0, 'tidak ada': 0.0, 'none': 0.0,
        'hamil': 0.5, 'menyusui': 0.5,
        'demam': 0.7, 'infeksi': 0.7,
        'penyakit ginjal': -0.3, 'ginjal': -0.3,
        'penyakit jantung': -0.2, 'jantung': -0.2
    }
    if c not in condition_map:
        return ("Error: kondisi kesehatan tidak valid. Pilihan: tidak, hamil, menyusui, demam, infeksi, penyakit ginjal, penyakit jantung.", None)
    condition_add = condition_map[c]
    
    # Kasus khusus bayi < 3 tahun
    if age < 3:
        return ("Usia < 3 tahun: masih diberi ASI. Rekomendasi asupan cairan khusus bayi ditentukan oleh dokter/ahli gizi.", None)
    
    # Rekomendasi dasar menurut data
    # Implementasi: 3-18 tahun (<=18), 18-64 (>18 sampai 64), >=65
    if 3 <= age <= 18:
        base = 1.6 if gender_key == 'laki-laki' else 1.4
        age_group = "Usia 3-18 tahun"
    elif 18 < age <= 64:
        base = 2.5 if gender_key == 'laki-laki' else 2.0
        age_group = "Usia 18-64 tahun"
    elif age >= 65:
        base = 2.0 if gender_key == 'laki-laki' else 1.8
        age_group = "Usia >=65 tahun"
    else:
        return ("Error: usia di luar rentang yang ditangani.", None)
    
    # Hitung total dan aman (tidak negatif)
    total = base + activity_add + condition_add
    if total < 0:
        total = 0.0
    
    # Siapkan pesan terperinci
    msg = (
        f"{age_group}, {gender_key}.\n"
        f"Rekomendasi dasar: {base:.2f} L\n"
        f"Tambahan dari aktivitas ({a}): {activity_add:+.2f} L\n"
        f"Penyesuaian kondisi kesehatan ({c}): {condition_add:+.2f} L\n"
        f"--> Total rekomendasi: {total:.2f} liter per hari."
    )
    return (msg, total)


# Contoh penggunaan interaktif (opsional)
if __name__ == "__main__":
    print("Contoh interaktif. Masukkan data pasien:")
    usia = input("Usia (tahun): ")
    jk = input("Jenis kelamin (L/P): ")
    aktif = input("Tingkat aktivitas (sedentari/ringan/sedang/berat/atlet): ")
    kondisi = input("Kondisi kesehatan (tidak/hamil/menyusui/demam/infeksi/penyakit ginjal/penyakit jantung): ")
    pesan, total = compute_water(usia, jk, aktif, kondisi)
    print("\nHasil:")
    print(pesan)
