Di sebuah kelas berisi 23 siswa, seberapa mungkin ada dua orang yang berulang tahun pada tanggal yang sama? Banyak orang menebak kecil sekali. Ternyata peluangnya sedikit di atas **50%**.

Untuk melihat alasannya, kita gabungkan cara menghitung dari pelajaran sebelumnya dengan rumus peluang:

$$P(A) = \frac{\text{banyak hasil yang diinginkan}}{\text{banyak semua hasil}}$$

## Mengambil beberapa sekaligus

Sebuah kantong berisi 5 bola merah dan 4 bola putih. Tiga bola diambil sekaligus. Berapa peluang mendapat tepat 2 merah?

- Semua hasil: ${}_9C_3 = 84$
- Yang diinginkan: 2 merah dari 5, lalu 1 putih dari 4, yaitu ${}_5C_2 \cdot {}_4C_1 = 10 \cdot 4 = 40$

$$P = \frac{40}{84} = \frac{10}{21}$$

**Hati-hati:** gunakan cara hitung yang sama di atas dan di bawah. Jika pembilangnya tidak memperhatikan urutan, penyebutnya juga tidak.

## Tepat sekian kali

Koin seimbang dilempar 5 kali. Ada $2^5 = 32$ hasil yang sama mungkinnya. Untuk tepat 3 gambar, pilih lemparan mana saja yang menunjukkan gambar:

$$P(\text{3 gambar}) = \frac{{}_5C_3}{32} = \frac{10}{32} = \frac{5}{16}$$

![Diagram batang banyak hasil dari lima lemparan koin. Untuk 0 sampai 5 gambar, banyaknya 1, 5, 10, 10, 5, dan 1.](/diagrams/lima-koin.svg)

Tinggi batangnya adalah baris ke-5 segitiga Pascal. Hasil di tengah lebih sering muncul, karena lebih banyak cara untuk mencapainya.

## Kembali ke ulang tahun

Hitung dulu peluang **semua** tanggalnya berbeda. Kita anggap ada 365 hari yang sama mungkinnya. Orang pertama bebas, orang kedua harus menghindari 1 tanggal, orang ketiga 2 tanggal, dan seterusnya:

$$\frac{365}{365} \cdot \frac{364}{365} \cdot \frac{363}{365} \cdots \frac{343}{365} \approx 0{,}493$$

Jadi, peluang paling sedikit dua orang sama adalah $1 - 0{,}493 = 0{,}507$.

![Grafik peluang ada ulang tahun yang sama terhadap banyak orang. Pada 23 orang peluangnya melewati 50 persen, dan pada 50 orang sekitar 97 persen.](/diagrams/ulang-tahun.svg)

Mengapa sebesar itu? Yang dibandingkan bukan 23 orang dengan satu tanggal, melainkan setiap **pasangan**. Dari 23 orang ada ${}_{23}C_2 = 253$ pasangan, dan masing-masing punya kesempatan untuk cocok.

Peluang ada yang berulang tahun sama dengan **kamu** jauh lebih kecil, sekitar 6%, karena hanya 22 pasangan yang memuat dirimu.

## Coba sendiri

1. Koin seimbang dilempar 4 kali. Berapa peluang muncul tepat 2 gambar?
2. Dari 4 bola merah dan 3 bola biru diambil 2 sekaligus. Berapa peluang warnanya berbeda?
3. Anggap setiap bulan lahir sama mungkinnya. Berapa peluang paling sedikit dua dari 4 orang lahir di bulan yang sama?

## Kunci jawaban

1. $\frac{3}{8}$
2. $\frac{4}{7}$
3. $\frac{41}{96} \approx 0{,}43$
