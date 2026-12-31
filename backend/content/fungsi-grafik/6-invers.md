Sebuah resep dari luar negeri meminta oven bersuhu 350°F. Ovenmu memakai derajat Celsius. Berapa suhu yang harus diatur?

Rumus yang biasa dihafal mengubah Celsius menjadi Fahrenheit:

$$F = 1{,}8C + 32$$

Kita perlu arah sebaliknya. Kurangi 32, lalu bagi dengan 1,8:

$$C = \frac{350 - 32}{1{,}8} \approx 177$$

## Membalik sebuah fungsi

Fungsi yang mengembalikan keluaran ke masukan asalnya disebut **fungsi invers**, ditulis $f^{-1}$. Jika $f(x) = y$, maka $f^{-1}(y) = x$.

**Hati-hati:** $f^{-1}(x)$ tidak sama dengan $\frac{1}{f(x)}$. Tanda $-1$ di sini bukan pangkat.

## Cara mencarinya

Tulis $y = f(x)$, nyatakan $x$ dalam $y$, lalu ganti nama $y$ menjadi $x$. Untuk $f(x) = \frac{2x + 1}{x - 3}$:

$$y(x - 3) = 2x + 1$$

$$xy - 2x = 3y + 1$$

$$x = \frac{3y + 1}{y - 2}$$

Jadi, $f^{-1}(x) = \frac{3x + 1}{x - 2}$ dengan $x \ne 2$. Periksa dengan satu angka: $f(4) = 9$, dan $f^{-1}(9) = \frac{28}{7} = 4$. Cocok.

## Grafiknya bercermin

Jika $(3, 4)$ berada pada grafik $f$, maka $(4, 3)$ berada pada grafik $f^{-1}$. Menukar kedua koordinat sama dengan mencerminkan terhadap garis $y = x$:

![Garis y = 2x − 2 dan inversnya y = x/2 + 1 saling bercermin terhadap garis y = x. Titik (3, 4) berpasangan dengan (4, 3).](/diagrams/cermin-invers.svg)

## Tidak semua fungsi bisa dibalik

Pada tarif fotokopi di pelajaran pertama, biaya Rp20.000 bisa berarti 80 atau 100 lembar. Dari biayanya saja, jumlah lembarnya tidak bisa dipastikan.

Fungsi memiliki invers hanya jika setiap keluaran berasal dari satu masukan. Periksa dengan **garis mendatar**: tidak boleh ada yang memotong grafik lebih dari sekali.

![Garis mendatar memotong parabola x² dua kali. Jika hanya bagian x ≥ 0 yang dipakai, garis itu memotong satu kali.](/diagrams/uji-garis-mendatar.svg)

Fungsi $f(x) = x^2$ gagal, karena $9$ berasal dari $3$ dan $-3$. Jika daerah asalnya dibatasi menjadi $x \ge 0$, inversnya ada, yaitu $f^{-1}(x) = \sqrt{x}$.

## Membalik sebuah rangkaian

Pagi hari kamu memakai kaus kaki, lalu sepatu. Untuk melepasnya, sepatu dulu, baru kaus kaki. Komposisi juga dibalik dari langkah terakhir:

$$(g \circ f)^{-1} = f^{-1} \circ g^{-1}$$

Misalnya, sebuah tas didiskon 20%, lalu dipotong voucher Rp30.000, dan akhirnya dibayar Rp130.000. Tambahkan dulu 30 ribu menjadi 160 ribu, lalu bagi dengan 0,8. Harga awalnya Rp200.000.

## Coba sendiri

1. Tentukan invers dari $f(x) = 5x - 4$.
2. Tentukan invers dari $f(x) = \frac{x}{x + 2}$.
3. Dengan diskon 20% lalu voucher Rp30.000, seseorang membayar Rp90.000. Berapa harga awalnya?

## Kunci jawaban

1. $f^{-1}(x) = \frac{x + 4}{5}$
2. $f^{-1}(x) = \frac{2x}{1 - x}$ dengan $x \ne 1$
3. Rp150.000
