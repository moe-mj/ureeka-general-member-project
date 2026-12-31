Sebuah penyakit diderita 1% penduduk. Tesnya mendeteksi 90% orang yang sakit, tetapi juga keliru menyatakan positif pada 10% orang yang sehat. Hasil tesmu positif. Seberapa besar kemungkinan kamu sakit?

Banyak orang menjawab 90%. Jawaban sebenarnya kurang dari 10%.

## Informasi baru mengubah peluang

Satu dadu dilempar. Peluang muncul angka 6 adalah $\frac{1}{6}$. Sekarang seseorang memberi tahu bahwa hasilnya **genap**. Kemungkinannya tinggal $2, 4, 6$, jadi peluangnya menjadi $\frac{1}{3}$.

![Enam hasil dadu. Setelah diketahui genap, hanya 2, 4, dan 6 yang tersisa, dan 6 adalah satu dari tiga.](/diagrams/dadu-genap.svg)

Ini disebut **peluang bersyarat**. Peluang $A$ jika $B$ sudah diketahui terjadi ditulis $P(A \mid B)$:

$$P(A \mid B) = \frac{P(A \text{ dan } B)}{P(B)}$$

Pembaginya $P(B)$, karena hanya hasil di dalam $B$ yang masih mungkin.

## Menghitung hasil tes

Bayangkan 1000 orang dites. Menghitung orang lebih mudah daripada menghitung persen:

![Dari 1000 orang, 10 sakit dan 990 sehat. Dari yang sakit, 9 positif. Dari yang sehat, 99 positif.](/diagrams/hasil-tes.svg)

- 10 orang sakit, dan 9 di antaranya positif.
- 990 orang sehat, dan 99 di antaranya juga positif.

Seluruhnya ada $9 + 99 = 108$ orang positif, tetapi hanya 9 yang sakit:

$$P(\text{sakit} \mid \text{positif}) = \frac{9}{108} = \frac{1}{12} \approx 8{,}3\%$$

Orang sehat jauh lebih banyak, jadi 10% dari mereka pun sudah melebihi semua orang yang sakit. Tes ini tetap berguna: kemungkinan sakitnya naik dari 1% menjadi sekitar 8%. Itulah sebabnya hasil positif biasanya diperiksa lagi dengan tes lain.

## Jangan tertukar

**Hati-hati:** $P(A \mid B)$ tidak sama dengan $P(B \mid A)$. Pada contoh tadi:

- $P(\text{positif} \mid \text{sakit}) = 90\%$
- $P(\text{sakit} \mid \text{positif}) \approx 8{,}3\%$

Contoh yang lebih mudah diingat: hampir semua pemain basket profesional bertubuh tinggi, tetapi hampir semua orang bertubuh tinggi bukan pemain basket profesional.

## Memeriksa kejadian saling bebas

Jika $P(A \mid B) = P(A)$, informasi tentang $B$ tidak mengubah apa pun. Artinya, $A$ dan $B$ **saling bebas**.

Pada satu dadu, misalkan $A$ adalah hasil genap dan $B$ adalah hasil paling besar 4. Dari $1, 2, 3, 4$ ada dua yang genap, jadi $P(A \mid B) = \frac{2}{4} = \frac{1}{2}$. Nilainya sama dengan $P(A)$, jadi keduanya saling bebas.

Bandingkan dengan dua kejadian yang tidak mungkin terjadi bersama, misalnya muncul 1 dan muncul 6. Jika yang satu terjadi, yang lain pasti tidak. Kejadian seperti itu justru **tidak** saling bebas.

## Coba sendiri

1. Satu dadu dilempar dan hasilnya diketahui lebih dari 3. Berapa peluang hasilnya genap?
2. Di sebuah kelas, 18 siswa ikut basket, 12 ikut futsal, dan 6 ikut keduanya. Seorang peserta futsal dipilih acak. Berapa peluang siswa itu juga ikut basket?
3. Tes yang sama dipakai pada kelompok yang 10% anggotanya sakit. Jika hasilnya positif, berapa peluang orang itu sakit?

## Kunci jawaban

1. $\frac{2}{3}$
2. $\frac{1}{2}$
3. $\frac{1}{2}$, karena dari 1000 orang ada 90 yang sakit dan positif, dan 90 yang sehat dan positif
