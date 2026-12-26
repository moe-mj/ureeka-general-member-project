Sebuah kereta mainan meluncur di lintasan miring. Setelah $t$ detik, jarak yang ditempuhnya $s(t) = t^2$ meter. Berapa kecepatannya **tepat** pada detik ke-2?

Kecepatan adalah jarak dibagi waktu. Masalahnya, pada satu saat tidak ada waktu yang berlalu, sehingga kita akan membagi dengan nol. Limit membantu kita melewati masalah ini.

## Kecepatan rata-rata pada selang yang makin pendek

Kecepatan rata-rata dari detik ke-2 sampai detik ke-3 adalah

$$\frac{s(3) - s(2)}{3 - 2} = \frac{9 - 4}{1} = 5 \text{ m/detik}$$

Sekarang pendekkan selangnya. Jika $h$ adalah panjang selang setelah detik ke-2:

$$
\begin{array}{c|cccc}
h & 1 & 0{,}1 & 0{,}01 & 0{,}001 \\ \hline
\text{rata-rata} & 5 & 4{,}1 & 4{,}01 & 4{,}001
\end{array}
$$

Angkanya mendekati $4$. Jadi, kecepatan pada detik ke-2 adalah $4$ m/detik.

## Gambarnya pada grafik

Kecepatan rata-rata adalah kemiringan garis yang memotong kurva di dua titik. Garis ini disebut **garis secan**. Ketika titik kedua digeser mendekati titik pertama, garis secan mendekati **garis singgung**, yaitu garis yang arahnya sama dengan arah kurva di titik itu.

![Kurva y = f(x) dengan dua garis secan dan satu garis singgung melalui titik yang sama. Makin dekat titik kedua, makin mirip garis secan dengan garis singgung.](/diagrams/garis-singgung.svg)

Kemiringan garis singgung inilah yang disebut **turunan**:

$$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}$$

Simbol $f'(x)$ dibaca "f aksen x". Kamu juga akan menemui penulisan $\frac{dy}{dx}$ untuk $y = f(x)$. Artinya sama.

## Menghitung turunan dari definisi

Ambil $f(x) = x^2$. Jabarkan pembilangnya dulu:

$$f(x+h) - f(x) = x^2 + 2xh + h^2 - x^2 = 2xh + h^2$$

Bagi dengan $h$, lalu ambil limitnya:

$$f'(x) = \lim_{h \to 0} \frac{2xh + h^2}{h} = \lim_{h \to 0} (2x + h) = 2x$$

Untuk $x = 2$, turunannya $2 \cdot 2 = 4$. Hasil ini sama dengan kecepatan kereta tadi. Bedanya, sekarang kita punya rumus untuk semua titik sekaligus.

## Persamaan garis singgung

Garis singgung kurva $y = x^2$ di titik $(3, 9)$ memiliki kemiringan $f'(3) = 6$. Persamaannya:

$$y - 9 = 6(x - 3)$$

atau $y = 6x - 9$.

## Tidak semua titik punya turunan

Grafik $f(x) = |x|$ berbentuk huruf V. Di sebelah kiri nol kemiringannya $-1$, sedangkan di sebelah kanan $1$. Tepat di $x = 0$ kedua sisi tidak sepakat, sehingga turunannya tidak ada di titik itu.

![Grafik y = |x| berbentuk V dengan ujung di 0. Kemiringannya −1 di sebelah kiri dan 1 di sebelah kanan.](/diagrams/nilai-mutlak.svg)

## Coba sendiri

1. Berapa laju perubahan rata-rata $f(x) = x^2$ dari $x = 1$ sampai $x = 4$?
2. Gunakan definisi untuk mencari turunan $f(x) = 3x + 2$.
3. Tentukan persamaan garis singgung $y = x^2$ di $x = 1$.

## Kunci jawaban

1. $5$
2. $f'(x) = 3$
3. $y = 2x - 1$
