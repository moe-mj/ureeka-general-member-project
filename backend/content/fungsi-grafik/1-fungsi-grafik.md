Sebuah tempat fotokopi memasang tarif Rp250 per lembar. Untuk 100 lembar atau lebih, tarifnya turun menjadi Rp200 per lembar. Berapa biaya untuk 80 lembar? Bagaimana dengan 100 lembar?

- 80 lembar: $80 \cdot 250 = 20.000$ rupiah
- 100 lembar: $100 \cdot 200 = 20.000$ rupiah

Ternyata sama. Bahkan 99 lembar, yang biayanya Rp24.750, lebih mahal daripada 100 lembar.

## Satu masukan, satu keluaran

Begitu jumlah lembarnya diketahui, biayanya pasti. Hubungan yang memberi **tepat satu** keluaran untuk setiap masukan disebut **fungsi**.

Jika $n$ adalah jumlah lembar, aturan tadi ditulis dalam dua bagian:

$$f(n) = \begin{cases} 250n & \text{jika } n < 100 \\ 200n & \text{jika } n \ge 100 \end{cases}$$

Dua masukan yang berbeda boleh memberi keluaran yang sama, seperti 80 dan 100 lembar. Yang tidak boleh adalah satu masukan dengan dua keluaran.

## Grafik sebagai kumpulan titik

Grafik fungsi $f$ berisi semua titik $(x, f(x))$. Masukan dibaca di sumbu mendatar dan keluaran di sumbu tegak.

![Grafik biaya fotokopi. Biaya naik lurus sampai mendekati 100 lembar, lalu turun ke 20 ribu rupiah tepat di 100 lembar dan naik lagi lebih landai. Biaya 80 lembar dan 100 lembar sama.](/diagrams/biaya-fotokopi.svg)

Lingkaran kosong berarti titik itu tidak termasuk, sedangkan titik penuh termasuk. Tepat di 100 lembar, biayanya 20 ribu rupiah, bukan 25 ribu.

## Uji garis tegak

Tidak semua kurva adalah grafik fungsi. Untuk memeriksanya, bayangkan garis tegak yang digeser dari kiri ke kanan. Jika ada garis yang memotong kurva lebih dari sekali, satu masukan memiliki beberapa keluaran, jadi kurva itu bukan grafik fungsi.

![Garis tegak memotong parabola satu kali, jadi parabola adalah grafik fungsi. Garis tegak memotong lingkaran dua kali, jadi lingkaran bukan grafik fungsi.](/diagrams/uji-garis-tegak.svg)

## Daerah asal dan daerah hasil

**Daerah asal** adalah semua masukan yang boleh dipakai. **Daerah hasil** adalah semua keluaran yang benar-benar muncul. Keduanya bisa dibaca sebagai bayangan grafik pada kedua sumbu:

![Kurva dari x = 1 sampai x = 6 dengan titik terendah di (2, 1) dan titik tertinggi di (6, 5). Bayangannya di sumbu x dari 1 sampai 6, dan di sumbu y dari 1 sampai 5.](/diagrams/bayangan-grafik.svg)

Daerah asalnya $1 \le x \le 6$ dan daerah hasilnya $1 \le y \le 5$.

**Hati-hati:** daerah hasil tidak selalu bisa dihitung dari kedua ujungnya saja. Pada grafik tadi, nilai terendah muncul di $x = 2$, bukan di ujung kiri.

Dari rumus, cari dulu masukan yang bermasalah. Pada $g(x) = \sqrt{9 - x}$, isi akarnya tidak boleh negatif, jadi daerah asalnya $x \le 9$. Hasil akar kuadrat tidak pernah negatif, jadi daerah hasilnya $y \ge 0$.

## Coba sendiri

1. Berapa biaya fotokopi 150 lembar?
2. Tentukan daerah asal dan daerah hasil $h(x) = \sqrt{x - 4} + 1$.
3. Pada $x = y^2$, apakah $y$ merupakan fungsi dari $x$?

## Kunci jawaban

1. Rp30.000
2. Daerah asal $x \ge 4$, daerah hasil $y \ge 1$
3. Bukan. Untuk $x = 4$ ada dua nilai, $y = 2$ dan $y = -2$
