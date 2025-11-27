import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Buat kanvas
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 700)
ax.set_ylim(0, 400)
ax.set_aspect('equal')
ax.set_facecolor('white')
ax.set_title("Bentuk Berwarna dengan Arsiran (Versi Python)", fontsize=14, fontweight='bold')

# Persegi Biru
square = patches.Rectangle((50, 100), 100, 100,
                           facecolor='none',
                           edgecolor='blue',
                           hatch='//',  # pola garis miring
                           linewidth=2)
ax.add_patch(square)

# Segitiga Hijau
triangle = patches.Polygon([[200, 200], [250, 100], [300, 200]],
                           closed=True,
                           facecolor='none',
                           edgecolor='green',
                           hatch='\\',
                           linewidth=2)
ax.add_patch(triangle)

# Lingkaran Cyan
circle = patches.Circle((380, 150), 50,
                        facecolor='cyan',
                        edgecolor='cyan',
                        linewidth=2)
ax.add_patch(circle)

# Jajargenjang Kuning
parallelogram = patches.Polygon([[460, 200], [520, 100], [620, 100], [560, 200]],
                                closed=True,
                                facecolor='none',
                                edgecolor='gold',
                                hatch='//',
                                linewidth=2)
ax.add_patch(parallelogram)

# Trapesium Ungu
trapezoid = patches.Polygon([[100, 300], [180, 250], [260, 250], [340, 300]],
                            closed=True,
                            facecolor='none',
                            edgecolor='purple',
                            hatch='..',
                            linewidth=2)
ax.add_patch(trapezoid)

# Belah Ketupat Merah
diamond = patches.Polygon([[400, 300], [450, 250], [500, 300], [450, 350]],
                          closed=True,
                          facecolor='none',
                          edgecolor='red',
                          hatch='xx',
                          linewidth=2)
ax.add_patch(diamond)

# Hilangkan sumbu
plt.axis('off')
plt.tight_layout()
plt.show()
