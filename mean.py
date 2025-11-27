import numpy as np

siswa = np.array(['bunga','feli','nura'])
ujian = np.array([[80,75,90,88],[70,60,85,78],[95,88,92,90]])

rata2_UjianMtk = ujian.mean(axis=1)
nilaiTerbesar = ujian.max()
ujian3 = ujian[0:3,2:3]

print(rata2_UjianMtk.round(1))
print(nilaiTerbesar)
print(ujian3)
