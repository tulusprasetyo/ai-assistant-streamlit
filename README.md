# AI Assistant (Streamlit)

Aplikasi Streamlit sederhana yang menggunakan Google Gemini (Generative AI) via paket `google-generativeai`.

## Cara jalan (lokal)

1. (Opsional tapi disarankan) buat virtualenv dan aktifkan:

```powershell
cd C:\chatbotmobil
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependensi:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Set environment variable `GEMINI_API_KEY` (sesi ini):

```powershell
$env:GEMINI_API_KEY = "YOUR_API_KEY_HERE"
```

4. Jalankan app:

```powershell
streamlit run streamlit_gemini_test.py
```

## Deploy ke Streamlit Community Cloud (dari GitHub)

1. Push repo Anda ke GitHub (lihat langkah di bawah).
2. Buka https://share.streamlit.io dan masuk dengan akun GitHub Anda.
3. Klik "New app", pilih repo, branch (mis. `main`) dan path file (`streamlit_gemini_test.py`).
4. Di halaman app settings, buka tab "Secrets" dan tambahkan secret:
   - Key: `GEMINI_API_KEY`
   - Value: (API key Anda dari Google Cloud Console)
5. Klik "Deploy". Streamlit akan menginstall `requirements.txt` dan menjalankan file yang Anda pilih.

Catatan: Jangan commit API key ke repo. Gunakan Streamlit Secrets untuk menyimpan kunci.

## Troubleshooting

- Jika muncul error `API key not valid`, pastikan:
  - Kunci yang Anda gunakan benar (salin ulang dari Google Cloud Console).
  - Generative Language API (`generativelanguage.googleapis.com`) sudah diaktifkan di project yang sama.
  - Billing aktif untuk project (jika diperlukan).
  - API key tidak memiliki pembatasan API atau domain yang mencegah penggunaan pada Streamlit Cloud (untuk testing, setkannya ke "No restrictions").

## Contoh perintah Git (PowerShell)

```powershell
cd C:\chatbotmobil
git init
git add .
git commit -m "Initial commit"
git branch -M main
# Ganti URL dengan repo GitHub yang Anda buat
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main
```

## Lisensi & keamanan

- Jangan simpan kunci API di repo publik.
- Gunakan secrets manager untuk kunci sensitif.

---
