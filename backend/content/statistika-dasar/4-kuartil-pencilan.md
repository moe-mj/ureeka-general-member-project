Selama sebelas hari, kamu mencatat lama menunggu ojek dalam menit. Setelah diurutkan, hasilnya:

$$2, \; 3, \; 5, \; 6, \; 7, \; 8, \; 9, \; 10, \; 12, \; 13, \; 30$$

Angka $30$ tampak berbeda sendiri. Apakah itu cukup jauh untuk disebut tidak biasa? Kita membutuhkan aturan yang jelas, bukan sekadar perasaan.

## Kuartil

Median membagi data terurut menjadi dua bagian. **Kuartil** membaginya menjadi empat:

- $Q_1$ adalah median dari setengah data yang bawah.
- $Q_2$ adalah median seluruh data.
- $Q_3$ adalah median dari setengah data yang atas.

Ada sebelas data, jadi mediannya data ke-6, yaitu $Q_2 = 8$. Median itu tidak kita ikutkan ke kedua bagian:

- Bagian bawah $2, 3, 5, 6, 7$, sehingga $Q_1 = 5$
- Bagian atas $9, 10, 12, 13, 30$, sehingga $Q_3 = 12$

![Sebelas data terurut. Median 8 berada di tengah, Q1 = 5 di tengah setengah bawah, dan Q3 = 12 di tengah setengah atas.](/diagrams/kuartil.svg)

Beberapa buku dan aplikasi memakai cara yang sedikit berbeda, sehingga hasil kuartilnya bisa berselisih. Ikuti cara yang dipakai di kelasmu.

## Jangkauan antarkuartil

Selisih $Q_3$ dan $Q_1$ disebut **jangkauan antarkuartil**:

$$JAK = Q_3 - Q_1 = 12 - 5 = 7$$

Angka ini menunjukkan rentang sekitar separuh data yang berada di tengah. Berbeda dengan jangkauan biasa, $JAK$ hampir tidak terpengaruh oleh nilai ekstrem.

## Menentukan pencilan

**Pencilan** adalah data yang letaknya jauh dari data lainnya. Aturan yang umum dipakai: sebuah data disebut pencilan jika berada di luar kedua batas ini.

$$\text{batas bawah} = Q_1 - 1{,}5 \cdot JAK$$

$$\text{batas atas} = Q_3 + 1{,}5 \cdot JAK$$

Untuk data tadi:

$$5 - 1{,}5 \cdot 7 = -5{,}5$$

$$12 + 1{,}5 \cdot 7 = 22{,}5$$

Karena $30 > 22{,}5$, data $30$ adalah pencilan. Data lainnya berada di dalam batas.

## Apa yang dilakukan dengan pencilan?

Jangan langsung menghapusnya. Cari tahu dulu penyebabnya:

- Jika **salah catat**, perbaiki atau keluarkan, lalu sebutkan alasannya.
- Jika **memang terjadi**, misalnya karena hujan deras, data itu tetap sah dan bisa jadi justru penting.

Aturan $1{,}5 \cdot JAK$ hanya menandai data yang perlu diperiksa. Aturan itu tidak membuktikan bahwa datanya salah.

## Diagram kotak garis

Diagram ini menampilkan lima angka sekaligus: data terkecil, $Q_1$, median, $Q_3$, dan data terbesar. Kotaknya terbentang dari $Q_1$ ke $Q_3$, dengan garis di median. Pencilan biasanya digambar sebagai titik terpisah.

![Diagram kotak garis lama menunggu ojek. Kotak dari 5 sampai 12 dengan garis median di 8, garis tepi dari 2 sampai 13, dan pencilan 30 di luar batas atas 22,5.](/diagrams/diagram-kotak-garis.svg)

Diagram kotak garis berguna untuk membandingkan beberapa kelompok. Kotak yang panjang berarti separuh data di tengah lebih menyebar.

## Coba sendiri

Gunakan data $4, 5, 7, 8, 10, 12, 15$.

1. Tentukan $Q_1$, median, dan $Q_3$.
2. Tentukan $JAK$ dan batas atas untuk pencilan.
3. Dengan batas itu, apakah hasil pengamatan $25$ termasuk pencilan?

## Kunci jawaban

1. $Q_1 = 5$, median $8$, $Q_3 = 12$
2. $JAK = 7$ dan batas atas $22{,}5$
3. Ya, karena $25 > 22{,}5$
