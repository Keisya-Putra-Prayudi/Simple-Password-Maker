# ==========================================
# VERSI BAHASA INDONESIA (ORIGINAL)
# ==========================================

import random
# untuk memanggil fitur yg bernama "random" ke dalam program, agar program berjalan hingga selesai dan berhasil

angka = "1234567890"
huruf = "abcdefghijklmnopqrstuvwxyz"
simbol = "@#*?!&$/+-£¢€¥™✓"
# variabel-variabel dasar yg berisi angka, huruf, dan simbol sebagai elemen pembuatan kombinasi acak password.

gabungan = huruf + angka + simbol
# variabel gabungan adalah variabel yang menggabungkan suatu variabel huruf, angka, dan simbol menjadi satu kesatuan.

nama = input("siapa nama kamu ? ketik disini: ")
# variabel yg akan menginput nama pembuat password lalu dikombinasikan menjadi 1 password yg utuh.

panjang = 5
# panjang adalah variabel yang menentukan seberapa panjang password yang dibutuhkan agar aman.

bagian_acak = ""
# variabel baru sebagai wadah untuk menyimpan kumpulan kombinasi karakter acak yang akan dibuat dari hasil penggabungan acak semua variabel huruf, angka, simbol.

for k in range(panjang):
    karakter_acak = random.choice(gabungan)
    bagian_acak = bagian_acak + karakter_acak
# memulai perulangan sebanyak (panjang) yaitu 5 kali atau sesuai yang dibutuhkan, lalu mengambil variabel-variabel huruf, angka, dan simbol yg semuanya berjumlah 5 untuk diacak dan menjadi variasi password agar memiliki variasi.

password_final = nama + "_" + bagian_acak
# membuat password akhir dengan menggabungkan nama kita, underscore, lalu bagian acak dari ketiga variabel utama.

print("Haloo", nama, "!")
print("Password buatan mu adalah:", password_final)
# menampilkan kalimat sapaan kepada pembuat password dan menampilkan hasil password yang telah dibuat berdasarkan semua proses yang dijalankan sebelumnya.



