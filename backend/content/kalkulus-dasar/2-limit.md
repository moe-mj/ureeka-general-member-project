Perhatikan fungsi berikut:

$$f(x) = \frac{x^2 - 4}{x - 2}$$

Di $x = 2$ fungsi ini tidak punya nilai, karena penyebutnya nol. Namun, kita masih bisa bertanya: nilai apa yang didekati $f(x)$ ketika $x$ mendekati $2$?

## Mendekati dari dua sisi

Coba masukkan bilangan yang makin dekat ke $2$, dari bawah dan dari atas:

$$
\begin{array}{c|cccc}
x & 1{,}9 & 1{,}99 & 2{,}01 & 2{,}1 \\ \hline
f(x) & 3{,}9 & 3{,}99 & 4{,}01 & 4{,}1
\end{array}
$$

Dari kedua sisi, hasilnya mendekati $4$. Kita menuliskannya sebagai

$$\lim_{x \to 2} \frac{x^2 - 4}{x - 2} = 4$$

dan membacanya "limit fungsi itu untuk $x$ mendekati $2$ adalah $4$".

![Grafik f(x) berupa garis lurus dengan lubang di titik (2, 4). Dari kiri dan dari kanan, grafik menuju titik yang sama.](/diagrams/limit-lubang.svg)

Limit menggambarkan apa yang terjadi **di sekitar** sebuah titik. Nilai fungsi tepat di titik itu boleh berbeda, bahkan boleh tidak ada.

## Cara menghitung limit

**Mulai dengan substitusi.** Untuk polinomial, limitnya sama dengan nilai fungsinya:

$$\lim_{x \to 3} (x^2 + 1) = 3^2 + 1 = 10$$

**Jika hasilnya $\frac{0}{0}$, sederhanakan dulu.** Bentuk $\frac{0}{0}$ bukan jawaban. Itu tanda bahwa kita perlu mengubah bentuk fungsinya, misalnya dengan memfaktorkan:

$$\frac{x^2 - 4}{x - 2} = \frac{(x-2)(x+2)}{x-2} = x + 2, \quad x \ne 2$$

Faktor $x - 2$ boleh dicoret karena $x$ hanya mendekati $2$, tidak pernah sama dengan $2$. Setelah itu, substitusi bisa dipakai:

$$\lim_{x \to 2} (x + 2) = 4$$

Hasilnya cocok dengan tabel tadi.

## Ketika limit tidak ada

Misalkan biaya parkir Rp3.000 untuk durasi sampai 1 jam, lalu langsung menjadi Rp5.000 begitu lewat 1 jam. Di sekitar $t = 1$:

- dari kiri, biayanya mendekati $3.000$, ditulis $\lim_{t \to 1^-}$
- dari kanan, biayanya mendekati $5.000$, ditulis $\lim_{t \to 1^+}$

![Grafik biaya parkir: Rp3.000 sampai 1 jam, lalu melompat ke Rp5.000 setelah lewat 1 jam.](/diagrams/biaya-parkir.svg)

Karena kedua sisi menuju angka yang berbeda, limit di $t = 1$ **tidak ada**. Limit hanya ada jika limit kiri dan limit kanan sama.

## Coba sendiri

1. Hitung $\lim_{x \to 3} (2x + 1)$.
2. Hitung $\lim_{x \to 5} \frac{x^2 - 25}{x - 5}$.
3. Hitung $\lim_{x \to 1} \frac{x^2 + 2x - 3}{x - 1}$.

## Kunci jawaban

1. $7$
2. $10$, karena bentuknya menjadi $x + 5$
3. $4$, karena bentuknya menjadi $x + 3$
