Kembali ke kertas yang dilipat. Setelah $x$ lipatan ada $2^x$ lapis. Berapa kali harus dilipat supaya jumlahnya paling sedikit 1000 lapis?

Sekarang yang dicari adalah **pangkatnya**. Kita tahu $2^9 = 512$ dan $2^{10} = 1024$, jadi jawabannya 10 lipatan. Untuk menyelesaikan $2^x = 1000$ dengan tepat, kita membutuhkan alat baru.

## Artinya

**Logaritma** menjawab pertanyaan: basis ini harus dipangkatkan berapa?

$$\log_a b = c \quad \text{artinya} \quad a^c = b$$

Contohnya $\log_2 8 = 3$, karena $2^3 = 8$.

![Dari 3 ke 8 dengan memangkatkan 2, dan dari 8 kembali ke 3 dengan logaritma basis 2.](/diagrams/bolak-balik-log.svg)

Beberapa contoh lain:

- $\log_{10} 1000 = 3$, karena $10^3 = 1000$
- $\log_5 \frac{1}{25} = -2$, karena $5^{-2} = \frac{1}{25}$
- $\log_7 1 = 0$, karena $7^0 = 1$

Banyak buku di Indonesia menulis $\log_2 8$ sebagai ${}^2\!\log 8$. Artinya sama. Jika basisnya tidak ditulis, biasanya yang dimaksud basis 10. Logaritma dengan basis $e$ ditulis $\ln$.

## Syaratnya

Basisnya harus positif dan bukan $1$. Bilangan di dalam logaritma harus **positif**, karena $a^c$ dengan $a > 0$ tidak pernah nol atau negatif. Jadi, $\log_2 (-8)$ tidak ada nilainya dalam bilangan real.

Hasil logaritmanya sendiri boleh negatif, seperti pada contoh kedua tadi.

## Sifat logaritma

Logaritma adalah pangkat, jadi sifatnya mengikuti sifat pangkat. Untuk $m$ dan $n$ positif:

$$\log_a (mn) = \log_a m + \log_a n$$

$$\log_a \frac{m}{n} = \log_a m - \log_a n$$

$$\log_a m^k = k \log_a m$$

Contohnya:

$$\log_{10} 4 + \log_{10} 25 = \log_{10} 100 = 2$$

**Hati-hati:** $\log_a (m + n)$ tidak sama dengan $\log_a m + \log_a n$. Tidak ada rumus sederhana untuk logaritma penjumlahan.

## Mengganti basis

Banyak kalkulator hanya memiliki tombol $\log$ dan $\ln$. Untuk basis lain:

$$\log_a b = \frac{\log b}{\log a}$$

Sekarang kita bisa menyelesaikan soal kertas:

$$\log_2 1000 = \frac{\log 1000}{\log 2} \approx \frac{3}{0{,}3010} \approx 9{,}97$$

Jumlah lipatan harus bulat, jadi kita bulatkan ke atas menjadi 10.

## Grafiknya

Logaritma adalah kebalikan dari eksponen. Jika titik $(2, 4)$ ada pada $y = 2^x$, titik $(4, 2)$ ada pada $y = \log_2 x$. Kedua grafik saling mencerminkan terhadap garis $y = x$:

![Grafik y = 2 pangkat x dan y = log basis 2 dari x, saling mencerminkan terhadap garis y = x.](/diagrams/cermin-logaritma.svg)

Grafik eksponen naik makin cepat. Grafik logaritma terus naik, tetapi makin lambat.

## Coba sendiri

1. Hitung $\log_3 81$.
2. Hitung $\log_2 \frac{1}{8}$.
3. Hitung $\log_6 9 + \log_6 4$.

## Kunci jawaban

1. $4$
2. $-3$
3. $2$
