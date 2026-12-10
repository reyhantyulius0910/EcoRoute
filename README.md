# EcoRoute

EcoRoute adalah website untuk menghitung perkiraan emisi karbon (CO₂)
dari perjalanan. Kamu dapat memilih moda transportasi, memasukkan jarak,
melihat hasil perhitungan, membandingkan emisi antar moda, dan menyimpan
riwayat perjalanan.

## 1. Membuka Website

1.  Buka file website `ecoroute.html` menggunakan browser seperti Google
    Chrome, Microsoft Edge, atau Firefox.
2.  Tunggu sampai halaman EcoRoute tampil.
3.  Website dapat digunakan tanpa login dan tidak meminta data pribadi.

## 2. Mengenal Menu Website

Pada bagian atas halaman, terdapat beberapa menu:

-   **Hitung**: menuju bagian kalkulator emisi.
-   **Tips**: menampilkan saran untuk mengurangi emisi transportasi.
-   **Metode**: menjelaskan rumus dan faktor emisi yang digunakan.

Pada halaman utama, tekan tombol **Mulai hitung** untuk langsung menuju
kalkulator. Tekan **Cara kerja** untuk melihat penjelasan metode
perhitungan.

## 3. Menghitung Emisi Perjalanan

Ikuti langkah berikut:

1.  Buka bagian **Hitung emisimu**.
2.  Pada bagian **Data perjalanan**, pilih salah satu moda transportasi:
    -   Mobil bensin
    -   Motor
    -   Bus diesel
    -   Bus listrik
    -   KRL / kereta
    -   Sepeda
    -   Jalan kaki
3.  Isi kolom **Jarak sekali jalan (km)** dengan jarak perjalanan dalam
    kilometer. Contoh: `12.5`.
4.  Isi **Perjalanan per hari** dengan jumlah perjalanan yang dilakukan
    setiap hari. Nilai awalnya adalah 2.
5.  Isi **Hari per minggu** dengan jumlah hari perjalanan dalam satu
    minggu. Nilai awalnya adalah 5 dan batas maksimalnya 7.
6.  Tekan tombol **Hitung emisi**.
7.  Lihat hasil perhitungan pada kartu **Hasil** di sebelah kanan atau
    di bawah formulir pada layar kecil.

Masukkan jarak lebih dari 0 km. Jumlah perjalanan per hari minimal 1,
sedangkan hari per minggu harus berada di antara 1 sampai 7. Website
akan menampilkan pesan jika data yang dimasukkan belum sesuai.

## 4. Memahami Hasil Perhitungan

Setelah tombol **Hitung emisi** ditekan, website menampilkan beberapa
informasi:

-   **Emisi per perjalanan**: perkiraan emisi CO₂ untuk satu kali
    perjalanan.
-   **Emisi per minggu**: perkiraan emisi berdasarkan jumlah perjalanan
    per hari dan hari perjalanan per minggu.
-   **Emisi per tahun**: perkiraan emisi selama 52 minggu.
-   **Pohon untuk menyerap emisi setahun**: perkiraan jumlah pohon
    berdasarkan asumsi penyerapan 21 kg CO₂ per pohon per tahun.
-   **Emisi yang dihemat per tahun**: perkiraan penghematan emisi
    dibandingkan dengan mobil bensin.
-   **Skor ramah lingkungan**: penilaian dari A+ sampai D. Skor A+
    menunjukkan moda tanpa emisi langsung dalam perhitungan, sedangkan D
    menunjukkan emisi yang lebih tinggi.
-   **Saran**: alternatif moda transportasi yang memiliki emisi lebih
    rendah untuk jarak tersebut.

## 5. Melihat Perbandingan Moda Transportasi

Setelah perhitungan berhasil, bagian **Perbandingan antar moda** akan
muncul.

Bagian ini menampilkan perkiraan emisi untuk jarak yang sama dengan
menggunakan tujuh pilihan moda transportasi. Bar berwarna hijau tua
menunjukkan moda yang sedang dipilih. Bar hijau muda menunjukkan moda
dengan emisi terendah.

Gunakan grafik ini untuk membandingkan perkiraan emisi setiap moda
transportasi.

## 6. Menyimpan Riwayat Perjalanan

Untuk menyimpan hasil perhitungan:

1.  Setelah hasil muncul, tekan tombol **Simpan ke riwayat**.
2.  Hasil perjalanan akan masuk ke bagian **Riwayat perjalanan**.
3.  Riwayat menampilkan moda transportasi, jarak, dan emisi setiap
    perjalanan.
4.  Website menyimpan maksimal 10 perjalanan terbaru.
5.  Bagian bawah riwayat menampilkan total emisi dari perjalanan yang
    tersimpan.

Riwayat disimpan pada penyimpanan lokal browser (`localStorage`). Data
tersebut tersimpan di browser yang digunakan, sehingga riwayat tidak
otomatis berpindah ke perangkat atau browser lain.

Untuk menghapus semua riwayat, tekan **Hapus riwayat** pada bagian
Riwayat perjalanan.

## 7. Melihat Tips Mengurangi Emisi

Buka menu **Tips** atau gulir ke bagian **Cara menurunkan emisi**.
Website menyediakan empat saran:

1.  **Kurangi perjalanan**: gabungkan beberapa urusan dalam satu rute
    atau gunakan kegiatan daring jika memungkinkan.
2.  **Pindah moda**: pertimbangkan KRL, bus, atau bus listrik untuk
    perjalanan rutin.
3.  **Kendaraan efisien**: rawat kendaraan dan jaga tekanan ban.
4.  **Jalan kaki dan bersepeda**: gunakan untuk perjalanan jarak dekat.

## 8. Melihat Metode dan Faktor Emisi

Bagian **Metode dan faktor emisi** menjelaskan bahwa EcoRoute
menggunakan pendekatan berbasis aturan (*rule-based*), bukan *machine
learning*.

Rumus yang digunakan:

``` text
CO₂ (kg) = Jarak (km) × Faktor emisi (g/km) ÷ 1000
```

Faktor emisi yang digunakan dalam website:

  Moda transportasi     Faktor emisi (g CO₂/km)
  ------------------- -------------------------
  Mobil bensin                              192
  Motor                                      84
  Bus diesel                                105
  Bus listrik                                45
  KRL / kereta                               41
  Sepeda                                      0
  Jalan kaki                                  0

Faktor emisi tersebut merupakan nilai ilustratif per penumpang. Hasil
kalkulator adalah estimasi, bukan pengukuran emisi secara langsung.

## 9. Contoh Penggunaan

Misalnya kamu ingin menghitung emisi perjalanan menggunakan motor dengan
data berikut:

-   Moda transportasi: Motor
-   Jarak sekali jalan: 12 km
-   Perjalanan per hari: 2
-   Hari per minggu: 5

Langkah penggunaan:

1.  Pilih **Motor**.
2.  Masukkan `12` pada kolom jarak.
3.  Masukkan `2` pada kolom perjalanan per hari.
4.  Masukkan `5` pada kolom hari per minggu.
5.  Tekan **Hitung emisi**.
6.  Periksa hasil emisi per perjalanan, per minggu, dan per tahun.
7.  Lihat grafik untuk membandingkan motor dengan moda transportasi
    lainnya.
8.  Tekan **Simpan ke riwayat** jika ingin menyimpan hasil tersebut.

## 10. Catatan Penggunaan

-   Gunakan satuan kilometer untuk mengisi jarak.
-   Masukkan angka yang sesuai dengan kondisi perjalanan.
-   Hasil perhitungan bergantung pada faktor emisi yang telah ditetapkan
    di website.
-   Sepeda dan jalan kaki memiliki faktor emisi langsung sebesar 0 dalam
    kalkulator.
-   Riwayat perjalanan tersimpan secara lokal di browser.
-   EcoRoute tidak memerlukan akun atau proses login.

------------------------------------------------------------------------

**EcoRoute**\
Proyek AI, SDG 13: Climate Action.
