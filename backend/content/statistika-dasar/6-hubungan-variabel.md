Lima siswa mencatat lama belajar mereka sebelum ujian dan nilai yang didapat. Data berikut hanya contoh:

$$
\begin{array}{c|ccccc}
\text{lama belajar (jam)} & 1 & 2 & 3 & 4 & 5 \\ \hline
\text{nilai} & 60 & 65 & 70 & 80 & 85
\end{array}
$$

Siswa yang belajar lebih lama tampaknya mendapat nilai lebih tinggi. Seberapa kuat hubungan ini, dan apa yang boleh kita simpulkan?

## Diagram pencar

Gambar setiap siswa sebagai satu titik, dengan lama belajar di sumbu $x$ dan nilai di sumbu $y$. Inilah **diagram pencar**. Dari polanya kita bisa melihat arah hubungan:

- **Positif**: ketika $x$ naik, $y$ cenderung naik.
- **Negatif**: ketika $x$ naik, $y$ cenderung turun.
- **Tidak ada hubungan linear**: titik-titiknya tidak mengikuti garis yang naik atau turun.

## Koefisien korelasi

Kekuatan hubungan linear diukur dengan **koefisien korelasi** $r$, yang nilainya dari $-1$ sampai $1$:

- Dekat $1$: titik-titiknya hampir membentuk garis naik.
- Dekat $-1$: titik-titiknya hampir membentuk garis turun.
- Dekat $0$: hampir tidak ada hubungan **linear**.

Untuk data tadi, $r \approx 0{,}99$, hubungan positif yang sangat kuat. Biasanya $r$ dihitung dengan kalkulator atau lembar kerja.

**Hati-hati:** $r$ hanya mengukur pola garis lurus. Data yang membentuk huruf U bisa memiliki $r$ mendekati nol, padahal hubungannya jelas. Selalu lihat diagramnya.

![Tiga diagram pencar: pola naik dengan r dekat 1, pola turun dengan r dekat −1, dan pola huruf U dengan r dekat 0.](/diagrams/pola-korelasi.svg)

## Garis untuk memprediksi

Garis yang paling cocok dengan data disebut **garis regresi**. Untuk data tadi:

$$\hat{y} = 52{,}5 + 6{,}5x$$

![Diagram pencar lima siswa. Titik-titiknya berada dekat garis regresi yang naik dari kiri ke kanan.](/diagrams/diagram-pencar.svg)

Tanda topi pada $\hat{y}$ berarti nilai perkiraan. Kemiringannya $6{,}5$: setiap tambahan satu jam belajar berkaitan dengan kenaikan nilai rata-rata $6{,}5$ poin pada data ini.

Untuk siswa yang belajar 3,5 jam, perkiraan nilainya

$$52{,}5 + 6{,}5 \cdot 3{,}5 = 75{,}25$$

## Jangan memprediksi terlalu jauh

Untuk 10 jam belajar, garis itu memberi $52{,}5 + 65 = 117{,}5$. Padahal nilai tertingginya 100. Data kita hanya mencakup 1 sampai 5 jam, dan kita tidak tahu apakah polanya berlanjut di luar itu.

## Korelasi bukan sebab-akibat

Penjualan es krim dan jumlah orang yang tenggelam bisa naik bersamaan. Apakah es krim menyebabkan orang tenggelam? Tentu tidak. Saat cuaca panas, lebih banyak orang membeli es krim **dan** lebih banyak orang berenang. Cuaca di sini adalah **variabel ketiga** yang memengaruhi keduanya.

Ketika dua hal berkorelasi, ada beberapa kemungkinan:

- yang pertama memengaruhi yang kedua
- yang kedua memengaruhi yang pertama
- ada variabel ketiga yang memengaruhi keduanya
- hanya kebetulan, terutama jika datanya sedikit

Untuk menunjukkan sebab-akibat, cara terkuat adalah **eksperimen**: bagi peserta secara acak ke dalam dua kelompok, beri perlakuan yang berbeda, lalu bandingkan hasilnya.

## Coba sendiri

1. Dengan garis regresi di atas, berapa perkiraan nilai siswa yang belajar 2 jam?
2. Apa arti $r = -0{,}9$?
3. Pada anak SD, ukuran sepatu berkorelasi positif dengan kemampuan membaca. Apa penjelasan yang masuk akal?

## Kunci jawaban

1. $65{,}5$
2. Hubungan linear negatif yang kuat: ketika satu variabel naik, yang lain cenderung turun
3. Ada variabel ketiga, yaitu usia. Anak yang lebih tua biasanya berkaki lebih besar dan sudah lebih lama belajar membaca
