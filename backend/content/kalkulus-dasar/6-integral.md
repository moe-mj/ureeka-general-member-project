Di pelajaran ketiga, kita mulai dari jarak dan mencari kecepatan. Sekarang kita balik pertanyaannya: jika kecepatan kereta mainan pada detik ke-$t$ adalah $v(t) = 2t$ meter per detik, berapa jarak yang ditempuhnya dalam 3 detik pertama?

Untuk menjawabnya, kita membutuhkan **integral**.

## Kebalikan dari turunan

Kita mencari fungsi yang turunannya $2t$. Salah satunya $t^2$. Namun $t^2 + 5$ dan $t^2 - 1$ juga cocok, karena turunan konstanta adalah nol. Karena itu, semua jawabannya ditulis dengan konstanta $C$:

$$\int 2t \, dt = t^2 + C$$

Ini disebut **integral tak tentu**. Aturan pangkatnya adalah kebalikan dari aturan pangkat pada turunan. Tambah pangkatnya satu, lalu bagi dengan pangkat yang baru:

$$\int x^n \, dx = \frac{x^{n+1}}{n+1} + C, \quad n \ne -1$$

Contohnya:

$$\int (3x^2 + 4x - 5) \, dx = x^3 + 2x^2 - 5x + C$$

Kamu selalu bisa memeriksa jawabannya dengan menurunkannya kembali.

## Integral sebagai luas

Bagi daerah di bawah kurva menjadi banyak persegi panjang tipis dengan tinggi $f(x)$ dan lebar $\Delta x$. Jumlah luasnya mendekati luas daerah itu. Makin tipis persegi panjangnya, makin tepat hasilnya. Nilai yang didekati disebut **integral tentu**:

$$\int_a^b f(x) \, dx$$

![Daerah di bawah kurva dari a sampai b dibagi menjadi persegi panjang tipis dengan tinggi f(x) dan lebar Δx.](/diagrams/luas-persegi-panjang.svg)

Untuk grafik kecepatan, tinggi dikali lebar berarti kecepatan dikali waktu, yaitu jarak. Itulah sebabnya luas di bawah grafik kecepatan sama dengan jarak yang ditempuh, selama kereta tidak berbalik arah.

## Teorema dasar kalkulus

Kedua gagasan tadi ternyata terhubung. Jika $f$ kontinu pada $[a, b]$ dan $F$ adalah fungsi yang turunannya $f$, maka

$$\int_a^b f(x) \, dx = F(b) - F(a)$$

Sekarang kita bisa menjawab soal kereta:

$$\int_0^3 2t \, dt = \Big[t^2\Big]_0^3 = 3^2 - 0^2 = 9 \text{ meter}$$

Kita bisa memeriksanya dengan gambar. Daerah di bawah $v(t) = 2t$ dari $0$ sampai $3$ berbentuk segitiga dengan alas $3$ dan tinggi $6$. Luasnya $\frac{1}{2} \cdot 3 \cdot 6 = 9$.

![Grafik v = 2t dari 0 sampai 3 detik. Daerah di bawahnya berbentuk segitiga dengan alas 3 dan tinggi 6, sehingga jaraknya 9 meter.](/diagrams/luas-jarak.svg)

Untuk daerah yang melengkung, rumus segitiga tidak bisa dipakai, tetapi integral tetap bisa:

$$\int_0^2 x^2 \, dx = \left[\frac{x^3}{3}\right]_0^2 = \frac{8}{3}$$

## Luas di bawah sumbu

Jika kurva berada di bawah sumbu $x$, integralnya bernilai negatif:

$$\int_0^2 (x - 2) \, dx = \left[\frac{x^2}{2} - 2x\right]_0^2 = 2 - 4 = -2$$

![Garis y = x − 2 berada di bawah sumbu x dari 0 sampai 2. Luas daerahnya 2, sedangkan integralnya −2.](/diagrams/luas-bawah-sumbu.svg)

Luas daerahnya sendiri tetap positif, yaitu $2$. Jadi, ketika soal menanyakan **luas**, periksa dulu apakah ada bagian kurva yang berada di bawah sumbu.

## Coba sendiri

1. Hitung $\int (6x^2 - 4x + 1) \, dx$.
2. Hitung $\int_1^3 (2x + 1) \, dx$.
3. Sebuah benda bergerak dengan kecepatan $v(t) = 3t^2$ meter per detik. Berapa jarak yang ditempuhnya dalam 2 detik pertama?

## Kunci jawaban

1. $2x^3 - 2x^2 + x + C$
2. $10$
3. $8$ meter
