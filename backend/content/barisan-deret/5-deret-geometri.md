Menurut sebuah cerita lama, penemu catur meminta hadiah yang terdengar sederhana: satu butir gandum di kotak pertama, dua di kotak kedua, empat di kotak ketiga, dan terus berlipat dua sampai kotak ke-64. Berapa butir seluruhnya?

![Papan catur dengan jumlah butir 1, 2, 4, 8, 16, 32, 64, dan 128 di baris pertama. Kotak terakhir berisi 2 pangkat 63 butir.](/diagrams/papan-catur.svg)

$$S = 1 + 2 + 4 + \dots + 2^{63}$$

## Trik mengalikan dengan rasio

Kalikan seluruh deret dengan 2:

$$2S = 2 + 4 + 8 + \dots + 2^{64}$$

Hampir semua sukunya sama dengan suku pada $S$. Kurangkan, dan yang tersisa hanya dua:

$$2S - S = 2^{64} - 1$$

Jadi, $S = 2^{64} - 1$, sekitar $1{,}8 \cdot 10^{19}$ butir. Jika satu butir beratnya 0,05 gram, seluruhnya lebih dari 900 miliar ton, kira-kira seribu kali panen gandum dunia dalam setahun.

## Rumusnya

Trik yang sama berlaku untuk semua deret geometri dengan $r \ne 1$:

$$S_n = \frac{a(r^n - 1)}{r - 1}$$

Untuk $0 < r < 1$, bentuk berikut lebih nyaman karena tidak ada bilangan negatif:

$$S_n = \frac{a(1 - r^n)}{1 - r}$$

Keduanya selalu memberi hasil yang sama. Jika $r = 1$, semua sukunya sama, sehingga $S_n = na$.

**Hati-hati:** pangkatnya $n$, bukan $n - 1$. Pada rumus suku ke-$n$ pangkatnya $n - 1$, dan keduanya sering tertukar.

## Contoh

Jumlah 6 suku pertama dari $2 + 6 + 18 + \dots$, dengan $a = 2$ dan $r = 3$:

$$S_6 = \frac{2(3^6 - 1)}{3 - 1} = 729 - 1 = 728$$

## Menabung setiap tahun

Kamu menabung Rp1.000.000 di **awal** setiap tahun, dengan bunga majemuk 6% per tahun. Berapa jumlahnya di akhir tahun ke-10?

Setoran terakhir berbunga satu kali, setoran sebelumnya dua kali, dan setoran pertama sepuluh kali. Dalam jutaan rupiah:

$$S = 1{,}06 + 1{,}06^2 + \dots + 1{,}06^{10}$$

Ini deret geometri dengan $a = 1{,}06$ dan $r = 1{,}06$:

$$S = \frac{1{,}06(1{,}06^{10} - 1)}{0{,}06} \approx 13{,}97$$

Tabunganmu sekitar Rp13.970.000, padahal yang kamu setor Rp10.000.000.

Cicilan dan dana pensiun dihitung dengan cara yang serupa.

## Coba sendiri

1. Hitung jumlah 8 suku pertama dari $3 + 6 + 12 + \dots$
2. Hitung $1 + \frac{1}{2} + \frac{1}{4} + \dots$ sampai 6 suku.
3. Pada pesan berantai di pelajaran sebelumnya, berapa orang yang menerima pesan dalam 5 putaran pertama?

## Kunci jawaban

1. $765$
2. $\frac{63}{32}$
3. $363$ orang
