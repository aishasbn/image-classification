# Image Classification — Deep Learning & Computer Vision Dashboard

Dashboard interaktif berbasis **Streamlit** untuk menampilkan ringkasan eksperimen, perbandingan metrik, kurva pelatihan, dan visualisasi hasil dari 4 notebook praktikum pengolahan citra & *deep learning* oleh **Aisha Sabina (3123600058)**.

Seluruh grafik dan metrik ditampilkan langsung dari hasil eksekusi yang telah diekstrak ke dalam `assets/` tanpa menjalankan ulang `model.fit()`.

---

## Ringkasan Eksperimen

| Notebook | Topik & Arsitektur | Dataset | Hasil Utama (Test Accuracy) |
| :--- | :--- | :--- | :---: |
| `01_Uji_Coba_Learning_Rate (1).ipynb` | Pengaruh Learning Rate SGD (`1.0` s.d. `1e-7`, 200 epoch) pada MLP | `make_blobs` (1.000 sampel, 3 kelas) | Rentang optimal `0.01 – 0.001` |
| `02_ransfer_Learning_Cifar10.ipynb` | Transfer Learning **VGG19** (ImageNet) + Custom Dense Head (21,24M params) | CIFAR-10 (32×32 RGB) | **83.40%** (30 epoch) |
| `03_Simple_CNN_Model_Cifar10.ipynb` | Simple CNN 1-blok Conv2D (82,8K params) + 3 Modul Fashion-MNIST | CIFAR-10 & Fashion-MNIST | **48.50%** (CIFAR-10) · **90.47%** (Fashion CNN) |
| `3123600058_AISHA_SABINA_CNN_MNIST_Fashion.ipynb` | CNN MNIST Digits + 3 Modul Fashion-MNIST (MLP, Callback, CNN & Feature Maps) | MNIST & Fashion-MNIST (28×28) | **98.82%** (MNIST CNN) · **91.24%** (Fashion CNN) |

---

## Struktur Proyek

```text
classification/
├── .streamlit/
│   └── config.toml                                    # Konfigurasi tema terang & warna aksen
├── assets/
│   ├── experiments_data.json                          # Metrik per-epoch hasil ekstraksi notebook
│   └── images/                                        # Visualisasi plot, prediksi & feature maps
├── 01_Uji_Coba_Learning_Rate (1).ipynb
├── 02_ransfer_Learning_Cifar10.ipynb
├── 03_Simple_CNN_Model_Cifar10.ipynb
├── 3123600058_AISHA_SABINA_CNN_MNIST_Fashion.ipynb
├── app.py                                             # Aplikasi dashboard Streamlit
├── requirements.txt                                   # Dependensi Python
└── README.md
```

---

## Cara Menjalankan di Lokal

1. **Clone repository** (atau buka folder proyek):
   ```bash
   git clone https://github.com/<username>/<nama-repo>.git
   cd <nama-repo>
   ```

2. **Install dependensi**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Streamlit**:
   ```bash
   streamlit run app.py
   ```
   Dashboard akan terbuka otomatis di browser pada `http://localhost:8501`.

---

## Tech Stack
- **Dashboard & Visualisasi:** Streamlit, Plotly, Pandas, Pillow
- **Eksperimen Notebook:** TensorFlow / Keras, Scikit-Learn, NumPy, Matplotlib
