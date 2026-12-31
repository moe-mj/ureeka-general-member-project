Harga sebuah tas Rp200.000. Kamu punya dua potongan: diskon 20% dan voucher Rp30.000. Mana yang sebaiknya dipakai lebih dulu?

![Dua urutan potongan untuk harga 200 ribu. Diskon dulu lalu voucher: 200, 160, 130. Voucher dulu lalu diskon: 200, 170, 136.](/diagrams/dua-urutan.svg)

Diskon dulu lebih murah Rp6.000. Urutannya ternyata berpengaruh.

## Merangkai dua fungsi

Tulis kedua potongan sebagai fungsi dari harga $x$ dalam ribuan rupiah:

$$d(x) = 0{,}8x \qquad v(x) = x - 30$$

Memakai diskon lalu voucher berarti hasil $d$ menjadi masukan $v$. Rangkaian seperti ini disebut **komposisi**:

$$(v \circ d)(x) = v(d(x)) = 0{,}8x - 30$$

Dengan urutan sebaliknya:

$$(d \circ v)(x) = d(v(x)) = 0{,}8(x - 30) = 0{,}8x - 24$$

Selisihnya selalu 6, berapa pun harganya. Pada urutan kedua, nilai vouchernya ikut terkena diskon.

## Membaca notasinya

Tulisan $(g \circ f)(x)$ dibaca "g bundaran f dari x". Fungsi yang paling dekat dengan $x$ dikerjakan lebih dulu:

![Masukan x masuk ke mesin f dan keluar sebagai f(x), lalu masuk ke mesin g dan keluar sebagai g(f(x)).](/diagrams/mesin-berantai.svg)

**Hati-hati:** $g \circ f$ bukan perkalian, dan urutan kerjanya dari kanan ke kiri.

## Menghitung rumusnya

Misalkan $f(x) = x^2 + 1$ dan $g(x) = 2x - 3$. Untuk $(g \circ f)(x)$, ganti setiap $x$ pada $g$ dengan seluruh isi $f(x)$:

$$g(f(x)) = 2(x^2 + 1) - 3 = 2x^2 - 1$$

Untuk urutan sebaliknya, ganti setiap $x$ pada $f$ dengan $2x - 3$:

$$f(g(x)) = (2x - 3)^2 + 1 = 4x^2 - 12x + 10$$

## Daerah asalnya

Keluaran fungsi pertama harus bisa diterima fungsi kedua. Jika $f(x) = x - 4$ dan $g(x) = \sqrt{x}$, maka

$$(g \circ f)(x) = \sqrt{x - 4}$$

Fungsi $f$ menerima semua bilangan, tetapi $g$ hanya menerima yang tidak negatif. Jadi, daerah asal komposisinya $x \ge 4$.

## Mengurai komposisi

Kadang kita perlu bekerja mundur. Fungsi $\sqrt{3x + 1}$ bisa dilihat sebagai dua langkah: hitung $3x + 1$, lalu tarik akarnya. Kemampuan melihat fungsi luar dan fungsi dalam ini diperlukan nanti untuk aturan rantai di kalkulus.

Contoh lain: diketahui $f(x) = 2x + 1$ dan $(g \circ f)(x) = 6x + 5$. Berapa $g(x)$? Tulis hasilnya memakai $2x + 1$:

$$6x + 5 = 3(2x + 1) + 2$$

Jadi, $g$ mengalikan masukannya dengan 3 lalu menambah 2, sehingga $g(x) = 3x + 2$.

## Coba sendiri

1. Jika $f(x) = x + 2$ dan $g(x) = x^2$, hitung $g(f(3))$ dan $f(g(3))$.
2. Jika $f(x) = 3x - 1$ dan $g(x) = x^2 + 2$, tentukan $(f \circ g)(x)$.
3. Jika $f(x) = 10 - 2x$ dan $g(x) = \sqrt{x}$, tentukan daerah asal $(g \circ f)(x)$.

## Kunci jawaban

1. $g(f(3)) = 25$ dan $f(g(3)) = 11$
2. $3x^2 + 5$
3. $x \le 5$
