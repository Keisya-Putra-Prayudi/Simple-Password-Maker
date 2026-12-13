# Simple Password Maker

Program pembuat kata sandi (*password generator*) sederhana berbasis teks (*Command Line Interface*) yang dibangun menggunakan bahasa pemrograman Python.

## Fitur Utama
- **Kombinasi Karakter Lengkap:** Mengacak kombinasi huruf kecil (`a-z`), angka (`0-9`), dan simbol khusus (`@#*?!&$/+-£¢€¥™✓`).
- **Personalisasi Nama:** Menggabungkan nama pengguna secara otomatis dengan 5 karakter acak sehingga menghasilkan format `nama_xxxxx`.
- **Tanpa Instalasi Tambahan:** Menggunakan modul bawaan Python (`random`), sehingga langsung dapat dijalankan tanpa menginstal pustaka eksternal.

## Cara Kerja Program
1. Menggabungkan variabel `huruf`, `angka`, dan `simbol` ke dalam satu kumpulan karakter (`gabungan`).
2. Meminta pengguna memasukkan nama melalui fungsi `input()`.
3. Melakukan perulangan sebanyak 5 kali menggunakan fungsi `random.choice()` untuk memilih 5 karakter acak.
4. Menggabungkan nama pengguna, tanda garis bawah (`_`), dan 5 karakter acak tersebut menjadi satu kata sandi utuh.

## Cara Menjalankan
1. Pastikan **Python 3** sudah terinstal di perangkat kamu.
2. Unduh file `password_maker.py` dari repositori ini.
3. Buka terminal atau Command Prompt (CMD), lalu jalankan perintah:
   ```bash
   python password_maker.py
   ```
4. Ketik nama kamu saat diminta, lalu program akan menampilkan hasil kata sandi acakmu.

## Pembuat
**Keisya Putra Prayudi**  
🌐 Portofolio: [https://keiii-portofolio-v6.netlify.app/](https://keiii-portofolio-v6.netlify.app/)

🌐 Instagram:
https://www.instagram.com/12_keyyy?dmpr=cml0emozYXB6ZWRo


---


# Simple Password Maker (English Version)

A simple text-based (*Command Line Interface*) password generator built using the Python programming language.

## Key Features
- **Complete Character Combination:** Randomly mixes lowercase letters (`a-z`), numbers (`0-9`), and special symbols (`@#*?!&$/+-£¢€¥™✓`).
- **Name Personalization:** Automatically combines the user's name with 5 random characters to produce the `name_xxxxx` format.
- **No External Dependencies:** Uses Python's built-in `random` module, allowing it to run directly without installing third-party libraries.

## How It Works
1. Combines the `letters`, `numbers`, and `symbols` variables into a single character pool (`combined`).
2. Prompts the user to enter their name using the `input()` function.
3. Loops 5 times using `random.choice()` to select 5 random characters.
4. Joins the user's name, an underscore (`_`), and the 5 random characters into one complete password.

## How to Run
1. Make sure **Python 3** is installed on your device.
2. Download the `password_maker.py` file from this repository.
3. Open your terminal or Command Prompt (CMD), then run the following command:
   ```bash
   python password_maker.py
   ```
4. Type your name when prompted, and the program will display your generated random password.

## Author
**Keisya Putra Prayudi**  
🌐 Portfolio: [https://keiii-portofolio-v6.netlify.app/](https://keiii-portofolio-v6.netlify.app/)

🌐 Instagram:
https://www.instagram.com/12_keyyy?dmpr=cml0emozYXB6ZWRo
