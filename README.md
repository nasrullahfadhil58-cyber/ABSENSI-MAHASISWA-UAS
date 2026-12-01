# SiHadir — Sistem Informasi Absensi Mahasiswa

Aplikasi desktop absensi mahasiswa menggunakan Python, CustomTkinter, dan SQLite. Tidak menggunakan HTML, CSS, JavaScript, atau framework web.

## Fitur
- Menambahkan dan menghapus data mahasiswa.
- Mencatat kehadiran dengan status Hadir, Izin, Sakit, atau Alpa.
- Mencegah NIM ganda.
- Mencegah pencatatan absensi ganda untuk mahasiswa pada tanggal yang sama.
- Dashboard jumlah mahasiswa, catatan absensi, dan total hadir.
- Rekap seluruh catatan absensi.
- Penyimpanan lokal menggunakan SQLite.

## Menjalankan di VS Code (Windows)

Buka folder proyek di VS Code, lalu buka Terminal:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Jika PowerShell memblokir aktivasi virtual environment, jalankan:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

## Menjalankan pengujian

```powershell
pytest -v
```

## Build aplikasi Windows (.exe)

```powershell
pyinstaller --noconfirm --onefile --windowed --name SiHadir main.py
```

File aplikasi akan dibuat di `dist/SiHadir.exe`.

GitHub Actions juga menjalankan pengujian otomatis pada push/pull request ke branch `main`. Jika pengujian berhasil dan ada push ke `main`, workflow membangun file EXE Windows dan mengunggahnya sebagai artifact pada halaman Actions.

## Struktur folder

```text
ABSENSI-MAHASISWA-PYTHON-DESKTOP/
├── .github/workflows/ci.yml
├── tests/test_database.py
├── database.py
├── main.py
├── requirements.txt
└── README.md
```

## Catatan
Database `absensi.db` dibuat otomatis di folder proyek saat aplikasi pertama kali dijalankan. Simpan file tersebut agar data tetap tersedia.
