Kamu menabung Rp1.000.000 dengan bunga 6% per tahun dan tidak pernah mengambilnya. Setelah 10 tahun, apakah tabunganmu bertambah $10 \cdot 6\% = 60\%$?

Lebih dari itu, asalkan bunganya ikut ditabung. Mulai tahun kedua, bunga dihitung juga dari bunga sebelumnya. Inilah **bunga majemuk**.

## Mengalikan, bukan menambah

Bertambah 6% berarti dikali $1{,}06$. Setelah $t$ tahun, pengalinya dipakai $t$ kali. Dalam jutaan rupiah:

$$M = 1 \cdot 1{,}06^t$$

Untuk $t = 10$, nilainya sekitar $1{,}791$, yaitu Rp1.791.000. Jika bunganya selalu dihitung dari tabungan awal, hasilnya hanya Rp1.600.000.

Makin lama, bedanya makin besar:

![Grafik tabungan Rp1 juta selama 30 tahun. Bunga majemuk melengkung naik sampai 5,74 juta, sedangkan bunga tunggal lurus sampai 2,8 juta.](/diagrams/bunga-majemuk.svg)

## Fungsi eksponen

Bentuk umumnya

$$f(x) = a \cdot b^x$$

dengan $a$ nilai awal dan $b$ **faktor pengali** untuk setiap langkah. Di sini $a > 0$, $b > 0$, dan $b \ne 1$.

- Jika $b > 1$, nilainya **tumbuh**.
- Jika $0 < b < 1$, nilainya **meluruh** mendekati nol, tetapi tidak pernah menjadi nol.

Bedakan dengan fungsi linear. Fungsi linear **bertambah** dengan jumlah yang sama di setiap langkah. Fungsi eksponen **dikalikan** dengan bilangan yang sama.

Naik $r\%$ berarti $b = 1 + \frac{r}{100}$, dan turun $r\%$ berarti $b = 1 - \frac{r}{100}$.

**Hati-hati:** naik 20% lalu turun 20% tidak kembali ke nilai semula, karena $1{,}2 \cdot 0{,}8 = 0{,}96$.

## Waktu paruh

Misalkan kadar suatu zat di dalam tubuh berkurang menjadi setengahnya setiap 6 jam. Jika awalnya 400 mg, setelah $t$ jam tersisa

$$N = 400 \cdot \left(\frac{1}{2}\right)^{t/6}$$

![Kurva peluruhan dari 400 mg. Setelah 6, 12, 18, dan 24 jam tersisa 200, 100, 50, dan 25 mg.](/diagrams/waktu-paruh.svg)

Dalam 24 jam ada empat kali waktu paruh, jadi sisanya $400 \cdot \frac{1}{16} = 25$ mg.

## Bilangan $e$

Bagaimana jika bunga 100% per tahun dibagi menjadi $n$ kali pembayaran? Setelah setahun, uangnya dikali $\left(1 + \frac{1}{n}\right)^n$:

$$
\begin{array}{c|cccc}
n & 1 & 12 & 365 & 10.000 \\ \hline
\text{pengali} & 2 & 2{,}613 & 2{,}715 & 2{,}718
\end{array}
$$

Nilainya naik, tetapi tidak melewati batas tertentu. Batas itu disebut $e \approx 2{,}71828$. Bilangan ini akan sering muncul di kalkulus, karena fungsi $e^x$ sama dengan turunannya sendiri.

## Coba sendiri

1. Sebuah koloni berisi 500 bakteri dan menjadi dua kali lipat setiap 3 jam. Berapa jumlahnya setelah 12 jam?
2. Harga motor Rp20.000.000 dan turun 10% setiap tahun. Berapa harganya setelah 2 tahun?
3. Pada $y = 5 \cdot 0{,}8^x$, berapa persen nilainya berkurang di setiap langkah?

## Kunci jawaban

1. $8000$ bakteri
2. Rp16.200.000
3. $20\%$
