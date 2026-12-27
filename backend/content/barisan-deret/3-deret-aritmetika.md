Hitung $1 + 2 + 3 + \dots + 100$ tanpa kalkulator. Menjumlahkannya satu per satu bisa dilakukan, tetapi ada cara yang jauh lebih cepat.

Pasangkan bilangan pertama dengan yang terakhir, kedua dengan yang kedua dari belakang, dan seterusnya:

$$1 + 100 = 101, \quad 2 + 99 = 101, \quad 3 + 98 = 101, \; \dots$$

Setiap pasangan berjumlah $101$, dan ada 50 pasangan. Hasilnya $50 \cdot 101 = 5050$.

## Deret

Penjumlahan suku-suku barisan disebut **deret**. Jumlah $n$ suku pertama ditulis $S_n$. Jadi, barisan adalah daftarnya, sedangkan deret adalah penjumlahannya.

## Rumusnya

Cara berpasangan bisa digambar. Susun $1 + 2 + 3 + 4 + 5$ seperti tangga, lalu tempelkan tangga kedua yang sama besar:

![Dua tangga yang masing-masing terdiri dari 1 + 2 + 3 + 4 + 5 persegi membentuk persegi panjang 5 kali 6.](/diagrams/tangga-ganda.svg)

Hasilnya persegi panjang $5 \times 6 = 30$. Satu tangga setengahnya, yaitu $15$.

Untuk semua deret aritmetika, caranya sama:

$$S_n = \frac{n}{2}(a + U_n)$$

Karena $U_n = a + (n - 1)b$, bisa juga ditulis

$$S_n = \frac{n}{2}\big(2a + (n - 1)b\big)$$

## Seluruh kursi bioskop

Baris pertama 20 kursi, baris ke-15 memiliki 76 kursi:

$$S_{15} = \frac{15}{2}(20 + 76) = 720$$

Bioskop dengan 15 baris itu memiliki 720 kursi.

**Hati-hati:** bedakan $U_{15}$ dan $S_{15}$. Yang pertama hanya baris ke-15, yang kedua seluruh 15 baris.

## Jumlah bilangan ganjil

Jumlahkan bilangan ganjil dari 1:

$$1 = 1, \quad 1 + 3 = 4, \quad 1 + 3 + 5 = 9, \; \dots$$

Hasilnya selalu bilangan kuadrat. Gambar ini menunjukkan alasannya: setiap bilangan ganjil melapisi persegi sebelumnya menjadi persegi yang lebih besar.

![Persegi 5 kali 5 tersusun dari lapisan 1, 3, 5, 7, dan 9 persegi kecil.](/diagrams/ganjil-persegi.svg)

$$1 + 3 + 5 + \dots + (2n - 1) = n^2$$

## Dari jumlah kembali ke suku

Selisih dua jumlah berurutan adalah suku terakhirnya:

$$U_n = S_n - S_{n-1} \quad (n \ge 2)$$

Misalnya $S_n = n^2 + 2n$. Maka $S_4 = 24$ dan $S_3 = 15$, sehingga $U_4 = 9$. Suku pertamanya langsung $U_1 = S_1 = 3$.

## Notasi sigma

Penjumlahan panjang bisa ditulis singkat dengan huruf Yunani sigma:

$$\sum_{k=1}^{5} (2k + 1) = 3 + 5 + 7 + 9 + 11 = 35$$

Bacanya: masukkan $k = 1$ sampai $k = 5$, lalu jumlahkan semua hasilnya.

## Coba sendiri

1. Hitung $2 + 4 + 6 + \dots + 100$.
2. Hitung jumlah 20 suku pertama dari $5 + 8 + 11 + \dots$
3. Diketahui $S_n = 3n^2$. Tentukan $U_5$.

## Kunci jawaban

1. $2550$
2. $670$
3. $27$
