Tabunganmu berbunga 6% per tahun, dan bunganya ikut ditabung. Berapa lama sampai jumlahnya menjadi dua kali lipat?

Kita mencari $x$ yang memenuhi

$$1{,}06^x = 2$$

Variabelnya ada di pangkat. Persamaan seperti ini disebut **persamaan eksponen**.

## Jika basisnya bisa disamakan

Coba cara ini dulu. Jika $a^m = a^n$ dengan $a > 0$ dan $a \ne 1$, maka $m = n$.

$$3^{2x - 1} = 27$$

$$3^{2x - 1} = 3^3$$

$$2x - 1 = 3 \quad \Rightarrow \quad x = 2$$

Kadang kedua ruas perlu diubah. Untuk $4^x = 8$, tulis keduanya dengan basis 2:

$$2^{2x} = 2^3 \quad \Rightarrow \quad x = \frac{3}{2}$$

## Jika basisnya tidak bisa disamakan

Ambil logaritma kedua ruas, lalu turunkan pangkatnya:

$$\log 1{,}06^x = \log 2$$

$$x \log 1{,}06 = \log 2$$

$$x = \frac{\log 2}{\log 1{,}06} \approx 11{,}9$$

![Kurva 1,06 pangkat x memotong garis y = 2 di sekitar x = 11,9.](/diagrams/dua-kali-lipat.svg)

Jika bunganya dibayar setiap akhir tahun, tabungan melewati dua kali lipat pada tahun ke-12.

Ada perkiraan cepat yang disebut **aturan 72**: bagi 72 dengan persen bunganya. Di sini $72 : 6 = 12$ tahun. Perkiraan ini cukup baik untuk bunga di sekitar 4% sampai 12%.

**Hati-hati:** $\frac{\log 2}{\log 1{,}06}$ bukan $\log \frac{2}{1{,}06}$. Yang dibagi adalah nilai logaritmanya.

## Persamaan yang menyerupai kuadrat

Perhatikan bahwa $4^x = (2^x)^2$. Pada

$$4^x - 5 \cdot 2^x + 4 = 0$$

misalkan $u = 2^x$. Persamaannya menjadi

$$u^2 - 5u + 4 = (u - 1)(u - 4) = 0$$

Jadi $2^x = 1$ atau $2^x = 4$, sehingga $x = 0$ atau $x = 2$. Jika ada nilai $u$ yang nol atau negatif, abaikan, karena $2^x$ selalu positif.

## Persamaan logaritma

Gabungkan dulu logaritmanya, lalu ubah ke bentuk pangkat:

$$\log_2 x + \log_2 (x - 2) = 3$$

$$\log_2 \big( x(x - 2) \big) = 3$$

$$x^2 - 2x = 8$$

$$(x - 4)(x + 2) = 0$$

Kita mendapat $x = 4$ atau $x = -2$. Sekarang **periksa syaratnya**: isi setiap logaritma harus positif. Untuk $x = -2$, $\log_2 x$ tidak ada nilainya. Jadi, satu-satunya jawaban adalah $x = 4$.

Periksa: $\log_2 4 + \log_2 2 = 2 + 1 = 3$. Benar.

## Coba sendiri

1. Selesaikan $2^{x + 1} = 32$.
2. Selesaikan $5^x = 20$, bulatkan sampai dua desimal.
3. Selesaikan $\log_3 (x + 1) = 2$.

## Kunci jawaban

1. $x = 4$
2. $x = \frac{\log 20}{\log 5} \approx 1{,}86$
3. $x = 8$
