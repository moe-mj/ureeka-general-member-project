Dari rumah ke sekolah, kamu harus berjalan 3 blok ke kanan dan 2 blok ke atas. Kamu hanya boleh bergerak ke kanan atau ke atas. Ada berapa rute?

Tulis banyak rute untuk mencapai setiap persimpangan. Kita hanya bisa datang dari kiri atau dari bawah, jadi setiap angka adalah **jumlah kedua angka** di kiri dan di bawahnya:

![Peta jalan berukuran 3 kali 2 blok. Setiap persimpangan diberi banyak rutenya, mulai dari 1 di rumah sampai 10 di sekolah.](/diagrams/rute-kota.svg)

Ada 10 rute.

## Rute sebagai kombinasi

Setiap rute terdiri atas 5 langkah: 3 ke kanan dan 2 ke atas. Kita hanya perlu memilih langkah keberapa saja yang ke atas:

$${}_5C_2 = 10$$

Hasilnya sama. Jadi, kombinasi bisa dihitung hanya dengan penjumlahan.

## Segitiga Pascal

Miringkan peta tadi, dan kita mendapat **segitiga Pascal**. Tepinya selalu 1, dan setiap angka lainnya adalah jumlah dua angka di atasnya:

![Segitiga Pascal dari baris 0 sampai baris 5. Pada baris 5, angka 10 berasal dari 4 + 6 di atasnya.](/diagrams/segitiga-pascal.svg)

Angka ke-$r$ pada baris ke-$n$ adalah ${}_nC_r$.

**Hati-hati:** baris dan posisinya dihitung dari **nol**. Baris $1, 5, 10, 10, 5, 1$ adalah baris ke-5, dan ${}_5C_2$ adalah angka ketiganya.

## Mengapa dijumlahkan?

Pilih 2 orang dari 5, dan perhatikan satu orang, misalnya Ani.

- Jika Ani ikut, pilih 1 orang lagi dari 4: ada ${}_4C_1 = 4$ cara.
- Jika Ani tidak ikut, pilih 2 orang dari 4: ada ${}_4C_2 = 6$ cara.

Jumlahnya $4 + 6 = 10$. Secara umum:

$${}_nC_r = {}_{n-1}C_{r-1} + {}_{n-1}C_r$$

## Menjabarkan pangkat

Angka yang sama muncul ketika kita menjabarkan $(a + b)^n$:

$$(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$

Untuk mendapat $a^2b$, kita memilih $b$ dari satu di antara tiga kurung. Ada ${}_3C_1 = 3$ cara, jadi koefisiennya 3.

Untuk $(x + 2)^4$, pakai baris ke-4, yaitu $1, 4, 6, 4, 1$:

$$x^4 + 4 \cdot 2x^3 + 6 \cdot 4x^2 + 4 \cdot 8x + 16$$

$$= x^4 + 8x^3 + 24x^2 + 32x + 16$$

Jangan lupa memangkatkan angka 2-nya juga.

## Jumlah satu baris

Jumlah baris ke-3 adalah $1 + 3 + 3 + 1 = 8 = 2^3$. Ini masuk akal: untuk setiap benda, kita bisa mengambilnya atau tidak. Dengan $n$ benda, ada $2^n$ pilihan.

## Coba sendiri

1. Berapa banyak rute untuk 4 blok ke kanan dan 3 blok ke atas?
2. Tulis baris ke-6 segitiga Pascal.
3. Berapa koefisien $x^2$ pada $(x + 3)^4$?

## Kunci jawaban

1. $35$
2. $1, 6, 15, 20, 15, 6, 1$
3. $54$
