# Iris Flower Classifier

Proyek *machine learning* untuk mengklasifikasikan spesies bunga Iris (**Setosa**, **Versicolor**, dan **Virginica**) berdasarkan empat ukuran morfologi kelopak dan mahkota bunga (*sepal length*, *sepal width*, *petal length*, dan *petal width*) menggunakan Python, `scikit-learn`, dan Docker.

## Tentang Proyek

Proyek ini menerapkan alur kerja *machine learning* terstruktur mulai dari pemuatan data, pembagian data latih dan uji (*train-test split* 80:20 dengan *stratified sampling*), pra-pemrosesan fitur menggunakan `StandardScaler`, hingga pelatihan model menggunakan `RandomForestClassifier` yang dibungkus dalam satu `Pipeline`. Model terlatih kemudian disimpan menggunakan `joblib` sehingga dapat digunakan kembali untuk prediksi melalui antarmuka baris perintah (*CLI*) maupun di dalam *container* Docker.

### Teknologi yang Digunakan

- **Bahasa Pemrograman:** Python 3.13
- **Machine Learning & Data:** `scikit-learn`, `pandas`, `numpy`, `joblib`
- **Containerization:** Docker

## Struktur Proyek

```text
iris-ml-classifier/
├── models/                 # Direktori penyimpanan model terlatih (.joblib)
├── src/
│   ├── train.py            # Skrip pelatihan, evaluasi akurasi, dan penyimpanan model
│   └── predict.py          # Skrip inferensi untuk memprediksi spesies bunga via CLI
├── .dockerignore           # Daftar file/folder yang dikecualikan saat build Docker
├── .gitignore              # Daftar file/folder yang diabaikan oleh Git
├── Dockerfile              # Konfigurasi image Docker untuk proses build dan runtime
├── README.md               # Dokumentasi proyek
└── requirements.txt        # Daftar dependensi library Python
```

---

## Cara Instalasi dan Menjalankan Proyek

Anda dapat menjalankan proyek ini menggunakan lingkungan Python lokal maupun melalui Docker.

### 1. Instalasi Secara Lokal

**Prasyarat:** Pastikan Python 3.12 atau versi yang lebih baru sudah terinstal di perangkat Anda.

1. **Clone repositori dan masuk ke folder proyek:**
   ```bash
   git clone [https://github.com/](https://github.com/)<username-github-anda>/iris-ml-classifier.git
   cd iris-ml-classifier
   ```

2. **Buat dan aktifkan *virtual environment* (`.venv`):**
   - **Windows (PowerShell):**
     ```powershell
     py -3 -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - **Windows (Command Prompt):**
     ```cmd
     py -3 -m venv .venv
     .venv\Scripts\activate
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Instal seluruh dependensi dari `requirements.txt`:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan proses pelatihan model (*training*):**
   Perintah ini akan melatih model, menampilkan skor akurasi pengujian, dan menyimpan file `models/iris_pipeline.joblib`.
   ```bash
   python src/train.py
   ```

5. **Jalankan prediksi spesies bunga:**
   Masukkan empat parameter ukuran bunga (dalam satuan sentimeter):
   ```bash
   python src/predict.py --sepal-length 5.1 --sepal-width 3.5 --petal-length 1.4 --petal-width 0.2
   ```

---

### 2. Instalasi Menggunakan Docker

**Prasyarat:** Pastikan Docker Desktop sudah terinstal dan berjalan di perangkat Anda.

1. **Bangun (*build*) Docker *image*:**
   Proses ini otomatis menginstal seluruh *library* yang dibutuhkan dan menjalankan `src/train.py` di dalam *image* sehingga model langsung siap digunakan.
   ```bash
   docker build -t iris-ml-classifier .
   ```

2. **Jalankan *container* dengan parameter bawaan:**
   ```bash
   docker run --rm iris-ml-classifier
   ```

3. **Jalankan *container* dengan parameter ukuran bunga kustom:**
   ```bash
   docker run --rm iris-ml-classifier --sepal-length 6.7 --sepal-width 3.0 --petal-length 5.2 --petal-width 2.3
   ```

---

## Contoh Parameter Pengujian

Berikut beberapa contoh kombinasi ukuran bunga (dalam cm) yang dapat digunakan untuk menguji hasil klasifikasi ketiga spesies:

| Spesies Target | `--sepal-length` | `--sepal-width` | `--petal-length` | `--petal-width` |
| :--- | :---: | :---: | :---: | :---: |
| **Setosa** | `5.1` | `3.5` | `1.4` | `0.2` |
| **Versicolor** | `5.9` | `3.0` | `4.2` | `1.5` |
| **Virginica** | `6.7` | `3.0` | `5.2` | `2.3` |