Kamu punya 40 meter pagar dan ingin membuat kebun berbentuk persegi panjang di samping tembok. Sisi yang menempel pada tembok tidak perlu dipagari. Berapa ukuran kebun yang paling luas?

Turunan bisa menjawab pertanyaan seperti ini, karena turunan memberi tahu kapan sebuah fungsi naik, turun, dan berbalik arah.

## Tanda turunan

- Jika $f'(x) > 0$ pada suatu selang, fungsi **naik** di selang itu.
- Jika $f'(x) < 0$ pada suatu selang, fungsi **turun** di selang itu.

Di puncak atau lembah yang mulus, garis singgungnya mendatar, sehingga $f'(x) = 0$. Titik di daerah asal tempat turunannya nol atau tidak ada disebut **titik kritis**. Titik-titik inilah yang perlu diperiksa.

## Mencari puncak dan lembah

Ambil $f(x) = x^3 - 3x$.

**Langkah 1.** Cari titik kritis:

$$f'(x) = 3x^2 - 3 = 3(x-1)(x+1) = 0$$

Titik kritisnya $x = -1$ dan $x = 1$.

**Langkah 2.** Periksa tanda $f'$ di antara titik-titik itu:

$$
\begin{array}{c|ccc}
\text{selang} & x < -1 & -1 < x < 1 & x > 1 \\ \hline
f'(x) & + & - & + \\
f(x) & \text{naik} & \text{turun} & \text{naik}
\end{array}
$$

**Langkah 3.** Simpulkan:

- Di $x = -1$ fungsi berubah dari naik ke turun, jadi ada **maksimum lokal** dengan nilai $f(-1) = 2$.
- Di $x = 1$ fungsi berubah dari turun ke naik, jadi ada **minimum lokal** dengan nilai $f(1) = -2$.

![Grafik x³ − 3x naik sampai maksimum lokal di (−1, 2), turun sampai minimum lokal di (1, −2), lalu naik lagi. Garis singgung di kedua titik itu mendatar.](/diagrams/puncak-lembah.svg)

Kata "lokal" berarti dibandingkan dengan titik-titik di sekitarnya. Fungsi ini tetap bisa bernilai lebih besar dari $2$, misalnya $f(3) = 18$.

**Hati-hati:** $f'(x) = 0$ belum tentu berarti puncak atau lembah. Pada $f(x) = x^3$, turunannya nol di $x = 0$, tetapi fungsi itu naik di kedua sisinya.

## Kembali ke kebun

Misalkan $x$ adalah panjang masing-masing dari dua sisi yang tegak lurus tembok. Pagar yang tersisa untuk sisi sejajar tembok adalah $40 - 2x$, sehingga luasnya

$$L(x) = x(40 - 2x) = 40x - 2x^2, \quad 0 \le x \le 20$$

![Kebun persegi panjang yang menempel pada tembok. Dua sisi tegak lurus tembok panjangnya x, dan sisi sejajar tembok panjangnya 40 − 2x.](/diagrams/kebun-tembok.svg)

Cari titik kritisnya:

$$L'(x) = 40 - 4x = 0 \quad \Rightarrow \quad x = 10$$

Karena $x$ dibatasi, periksa juga kedua ujungnya: $L(0) = 0$, $L(10) = 200$, dan $L(20) = 0$. Jadi, kebun terluas berukuran $10 \times 20$ meter dengan luas $200$ meter persegi.

## Pola untuk soal cerita

1. Tentukan besaran yang ingin dibuat paling besar atau paling kecil.
2. Tulis besaran itu sebagai fungsi satu variabel, lengkap dengan batasnya.
3. Cari titik kritis dari turunannya.
4. Bandingkan nilai fungsi di titik kritis dan di ujung selang, lalu jawab dengan satuan yang benar.

## Coba sendiri

1. Tentukan nilai minimum $f(x) = x^2 - 6x + 10$.
2. Tentukan maksimum dan minimum lokal $f(x) = x^3 - 12x$.
3. Dengan 60 meter pagar dan tanpa tembok, berapa ukuran kebun persegi panjang yang paling luas?

## Kunci jawaban

1. Nilai minimumnya $1$, di $x = 3$
2. Maksimum lokal $16$ di $x = -2$, minimum lokal $-16$ di $x = 2$
3. $15 \times 15$ meter, dengan luas $225$ meter persegi
