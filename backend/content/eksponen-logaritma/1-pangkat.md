Ambil selembar kertas setebal 0,1 mm, lalu lipat dua. Tebalnya menjadi dua lapis. Lipat lagi, empat lapis. Seandainya kertas itu bisa dilipat 20 kali, setebal apa tumpukannya?

Setiap lipatan mengalikan jumlah lapis dengan 2. Setelah 20 lipatan, jumlahnya $2 \cdot 2 \cdot 2 \cdots$ sebanyak 20 kali. Kita menulisnya $2^{20}$.

![Tumpukan kertas setelah 0, 1, 2, 3, dan 4 lipatan memiliki 1, 2, 4, 8, dan 16 lapis.](/diagrams/lipat-kertas.svg)

Hasilnya $2^{20} = 1.048.576$ lapis. Dengan tebal 0,1 mm per lapis, tingginya sekitar 105 meter.

## Artinya

Pada $a^n$, bilangan $a$ disebut **basis** dan $n$ disebut **pangkat** atau eksponen. Untuk $n$ bilangan bulat positif, $a^n$ berarti $a$ dikalikan sebanyak $n$ faktor.

**Hati-hati:** $-3^2 = -9$, sedangkan $(-3)^2 = 9$. Tanpa kurung, pangkat hanya berlaku untuk $3$.

## Sifat pangkat

Semua sifat ini bisa ditemukan dengan menghitung banyaknya faktor:

$$a^m \cdot a^n = a^{m+n}$$

$$\frac{a^m}{a^n} = a^{m-n} \quad (a \ne 0)$$

$$(a^m)^n = a^{mn}$$

$$(ab)^n = a^n b^n$$

Contohnya, $2^3 \cdot 2^4$ berisi $3 + 4 = 7$ faktor, jadi hasilnya $2^7 = 128$. Basisnya tetap $2$, bukan $4$.

Sifat pertama hanya berlaku untuk **perkalian** dengan basis yang sama. Penjumlahan $2^3 + 2^4$ harus dihitung biasa: $8 + 16 = 24$.

## Pangkat nol dan negatif

Setiap kali pangkat berkurang satu, hasilnya dibagi dengan basisnya. Teruskan pola itu melewati nol:

![Pangkat dua dari 2³ sampai 2⁻². Nilainya 8, 4, 2, 1, 1/2, dan 1/4, setiap langkah dibagi 2.](/diagrams/pangkat-turun.svg)

Jadi, untuk $a \ne 0$:

$$a^0 = 1 \qquad a^{-n} = \frac{1}{a^n}$$

Pangkat negatif tidak membuat hasilnya negatif. Nilai $2^{-3}$ adalah $\frac{1}{8}$, bukan $-8$.

## Notasi ilmiah

Bilangan yang sangat besar atau kecil lebih mudah ditulis dengan pangkat 10. Jarak Bumi ke Matahari sekitar $150.000.000$ km, atau $1{,}5 \cdot 10^8$ km. Cahaya menempuh sekitar $3 \cdot 10^5$ km setiap detik, jadi waktu tempuhnya

$$\frac{1{,}5 \cdot 10^8}{3 \cdot 10^5} = 0{,}5 \cdot 10^3 = 500 \text{ detik}$$

Itu sedikit lebih dari 8 menit.

## Coba sendiri

1. Hitung $5^{-2}$.
2. Sederhanakan $(3x^2)^3$.
3. Sederhanakan $\frac{x^7 \cdot x^2}{x^4}$ dengan $x \ne 0$.

## Kunci jawaban

1. $\frac{1}{25}$
2. $27x^6$
3. $x^5$
