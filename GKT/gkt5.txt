# gkt5.py
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- Fungsi tambahan untuk membuat pola arsiran custom (userfill) ---
def apply_userfill(ax, patch, pattern_size=8):
    """Buat pola titik diagonal dan clip ke dalam patch."""
    N = pattern_size
    img = np.zeros((N, N, 4), dtype=np.uint8)
    img[..., :] = [255, 255, 255, 0]  # transparan
    color = np.array([255, 179, 186, 200], dtype=np.uint8)  # pastel pink

    # titik diagonal
    for i in range(N):
        for j in range(N):
            if (i + j) % 4 == 0:
                img[i, j] = color

    # ambil bounding box patch
    bb = patch.get_extents()
    xmin, ymin, xmax, ymax = bb.xmin, bb.ymin, bb.xmax, bb.ymax

    xspan = xmax - xmin
    yspan = ymax - ymin
    nx = max(1, int(xspan / N * 6))
    ny = max(1, int(yspan / N * 6))

    tiled = np.tile(img, (ny, nx, 1))
    im = ax.imshow(tiled, extent=(xmin, xmax, ymin, ymax),
                   origin='lower', interpolation='nearest', zorder=2)
    im.set_clip_path(patch)

# --- Setup kanvas ---
fig, ax = plt.subplots(figsize=(12, 8))
ax.set_xlim(0, 900)
ax.set_ylim(0, 650)
ax.set_aspect('equal')
ax.set_facecolor('white')
ax.set_title("Penggambaran Polygon Berarsir — Python (Matplotlib)", fontsize=14, fontweight='bold')

# Daftar pola arsiran
pattern_map = {
    "empty": {"hatch": None, "facecolor": "none"},
    "solid": {"hatch": None, "facecolor": "#FFD6E0"},
    "line": {"hatch": "-", "facecolor": "none"},
    "ltslash": {"hatch": "|", "facecolor": "none"},
    "slash": {"hatch": "/", "facecolor": "none"},
    "bkslash": {"hatch": "\\\\", "facecolor": "none"},
    "ltbkslash": {"hatch": "//", "facecolor": "none"},
    "hatch": {"hatch": "+", "facecolor": "none"},
    "xhatch": {"hatch": "x", "facecolor": "none"},
    "interleave": {"hatch": "||", "facecolor": "none"},
    "widedot": {"hatch": "o", "facecolor": "none"},
    "closeddot": {"hatch": ".", "facecolor": "none"},
    "userfill": {"hatch": None, "facecolor": "#E2F0CB"}
}

# 13 posisi (disesuaikan agar cukup)
positions = [
    (80, 500), (320, 500), (560, 500), (800, 500),
    (80, 320), (320, 320), (560, 320), (800, 320),
    (80, 140), (320, 140), (560, 140), (800, 140),
    (440, 30)   # tambahan untuk userfill agar tidak error
]

labels = list(pattern_map.keys())  # total 13 label

# Gambar objek
for i, name in enumerate(labels):
    x, y = positions[i]
    props = pattern_map[name]
    hatch = props["hatch"]
    face = props["facecolor"]

    # Tentukan jenis objek berdasarkan urutan
    if i % 5 == 0:
        # Persegi panjang
        shape = patches.Rectangle((x, y), 140, 90,
                                  facecolor=face,
                                  edgecolor='black',
                                  hatch=hatch,
                                  linewidth=1.5)
    elif i % 5 == 1:
        # Lingkaran
        shape = patches.Circle((x + 70, y + 45), 45,
                               facecolor=face,
                               edgecolor='black',
                               hatch=hatch,
                               linewidth=1.5)
    elif i % 5 == 2:
        # Elips
        shape = patches.Ellipse((x + 70, y + 45), 130, 80,
                                facecolor=face,
                                edgecolor='black',
                                hatch=hatch,
                                linewidth=1.5)
    elif i % 5 == 3:
        # Segitiga
        pts = np.array([[x, y], [x + 140, y + 30], [x + 70, y + 90]])
        shape = patches.Polygon(pts, closed=True,
                                facecolor=face,
                                edgecolor='black',
                                hatch=hatch,
                                linewidth=1.5)
    else:
        # Poligon tak beraturan
        pts = np.array([[x, y + 20], [x + 60, y + 90],
                        [x + 140, y + 60], [x + 100, y],
                        [x + 40, y - 10]])
        shape = patches.Polygon(pts, closed=True,
                                facecolor=face,
                                edgecolor='black',
                                hatch=hatch,
                                linewidth=1.5)

    ax.add_patch(shape)

    # Tambahkan arsiran custom
    if name == "userfill":
        apply_userfill(ax, shape, pattern_size=6)

    # Tulis nama arsiran di atas objek
    ax.text(x + 70, y + 110, name,
            ha='center', va='bottom', fontsize=10, fontfamily='sans-serif')

# Hilangkan sumbu
plt.axis('off')
plt.tight_layout()
plt.show()
