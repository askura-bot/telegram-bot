# 📊 Telegram Bot to Google Sheets

Bot Telegram yang otomatis menyimpan pesan ke Google Sheets dan memperbarui data jika pesan diedit.

Project ini dibuat menggunakan:
- Python
- python-telegram-bot v20
- Google Sheets API (gspread)
- Docker (optional untuk deployment)

---

## 🚀 Fitur

✅ Menyimpan pesan baru ke Google Sheets  
✅ Mendeteksi pesan yang diedit  
✅ Memperbarui baris sesuai Message ID  
✅ Otomatis membuat header jika belum ada  
✅ Logging ke file `bot.log`  
✅ Support Docker deployment  

---

## 🗂 Struktur Project

telegram-bot/
│
├── bot.py
├── requirements.txt
├── Dockerfile
├── .env (private)
├── credentials.json (private)
├── .gitignore
└── README.md

---

## 🔐 Setup Environment Variable (.env)

Buat file baru bernama:

.env

Isi dengan format berikut:

TOKEN=ISI_TOKEN_BOT_KAMU
SHEET_ID=ISI_GOOGLE_SHEET_ID
CREDS_FILE=credentials.json

### Keterangan:

- `TOKEN` → Token dari BotFather
- `SHEET_ID` → ID Google Sheet (di URL spreadsheet)
- `CREDS_FILE` → Nama file credential Google Service Account

Contoh URL Sheet:

https://docs.google.com/spreadsheets/d/1Gt_MhHzuZyDihOxgfxXjk4-9ZUw4YV5wj7_-OvlKaWo/edit


SHEET_ID adalah bagian setelah `/d/`:

1Gt_MhHzuZyDihOxgfxXjk4-9ZUw4YV5wj7_-OvlKaWo

---

## 🔑 Setup Google Service Account

1. Masuk ke Google Cloud Console
2. Buat Service Account
3. Download file JSON
4. Rename menjadi:

credentials.json

5. Letakkan di folder project
6. Share Google Sheet ke email service account tersebut (beri akses Editor)

---

## 🐍 Menjalankan Tanpa Docker

### 1️⃣ Buat virtual environment

python -m venv venv

Aktifkan:

Linux / Mac:
source venv/bin/activate

Windows:
venv\Scripts\activate

### 2️⃣ Install dependency

pip install -r requirements.txt

### 3️⃣ Jalankan bot

python bot.py

---

## 🐳 Menjalankan Dengan Docker

### 1️⃣ Build Image

docker build -t telegram-bot .

### 2️⃣ Run Container

docker run --env-file .env telegram-bot

### Run di background (production mode):

docker run -d
--name telegram-bot
--env-file .env
--restart unless-stopped
telegram-bot

---

## 📦 Deploy ke VPS (Recommended)

Di VPS:

git clone <repo>
cd telegram-bot

Upload manual:
- `.env`
- `credentials.json`

Lalu:

docker build -t telegram-bot .
docker run -d --env-file .env --restart unless-stopped --name telegram-bot telegram-bot

---

## 🛡 Security Notes

⚠ Jangan pernah upload:
- `.env`
- `credentials.json`

Pastikan sudah ada `.gitignore`:

.env
credentials.json
pycache/
*.pyc
bot.log
venv/

---

## 📄 Logging

Bot menyimpan log di:

bot.log

Untuk melihat log container:

docker logs -f telegram-bot

---

## 🧠 Cara Kerja

1. Bot menerima pesan
2. Mengecek apakah Message ID sudah ada
3. Jika belum → append row
4. Jika ada → update row
5. Jika pesan diedit → update kolom pesan + waktu edit

---

## 🏁 Status

Project siap untuk:
- Local Development
- Docker Deployment
- VPS Production
- GitHub Upload

---

## 👨‍💻 askura_48

Created for learning DevOps & Telegram Bot integration.