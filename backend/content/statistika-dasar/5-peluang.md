Sebuah koin dilempar lima kali dan selalu muncul gambar. Apakah lemparan berikutnya lebih mungkin angka? Banyak orang menjawab ya. Mari kita lihat apa kata **peluang**.

## Menghitung peluang

Jika semua hasil sama mungkinnya, peluang suatu kejadian $A$ adalah

$$P(A) = \frac{\text{banyak hasil yang diinginkan}}{\text{banyak semua hasil}}$$

Pada pelemparan satu dadu, ada enam hasil. Peluang muncul bilangan genap adalah $\frac{3}{6} = \frac{1}{2}$.

Nilai peluang selalu di antara $0$ dan $1$. Nilai $0$ berarti mustahil, dan $1$ berarti pasti terjadi.

**Hati-hati:** rumus ini hanya berlaku jika semua hasil sama mungkinnya. Besok bisa hujan atau tidak hujan, tetapi itu tidak berarti peluang hujan $\frac{1}{2}$.

## Kejadian yang tidak terjadi

Peluang $A$ **tidak** terjadi adalah $1 - P(A)$. Cara ini sangat membantu untuk soal "paling sedikit satu".

Jika koin dilempar tiga kali, berapa peluang muncul paling sedikit satu angka? Kebalikannya adalah tidak ada angka sama sekali, yaitu satu dari delapan hasil:

$$1 - \frac{1}{8} = \frac{7}{8}$$

## Kejadian A atau B

$$P(A \text{ atau } B) = P(A) + P(B) - P(A \text{ dan } B)$$

Pada satu dadu, berapa peluang muncul bilangan genap atau lebih dari 4? Bilangan genapnya $2, 4, 6$, dan yang lebih dari 4 adalah $5, 6$. Angka $6$ terhitung dua kali, jadi dikurangi sekali:

$$\frac{3}{6} + \frac{2}{6} - \frac{1}{6} = \frac{4}{6} = \frac{2}{3}$$

![Diagram Venn hasil satu dadu. Lingkaran genap berisi 2, 4, 6 dan lingkaran lebih dari 4 berisi 5, 6. Angka 6 berada di irisannya, sedangkan 1 dan 3 di luar.](/diagrams/genap-atau-lebih.svg)

## Kejadian A dan B

Dua kejadian disebut **saling bebas** jika hasil yang satu tidak memengaruhi yang lain. Peluang keduanya terjadi didapat dengan mengalikan. Untuk dua koin yang sama-sama menunjukkan gambar:

$$\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$$

Jika kejadian pertama memengaruhi yang kedua, peluang kedua harus disesuaikan. Sebuah kantong berisi 3 bola merah dan 2 bola biru. Dua bola diambil satu per satu tanpa dikembalikan. Peluang keduanya merah:

$$\frac{3}{5} \cdot \frac{2}{4} = \frac{3}{10}$$

Pada pengambilan kedua, bola merah tinggal 2 dan seluruh bola tinggal 4.

![Diagram pohon pengambilan dua bola. Cabang merah pertama berpeluang 3/5, lalu merah kedua 2/4.](/diagrams/dua-bola.svg)

## Kembali ke koin

Setiap lemparan saling bebas. Koin tidak mengingat hasil sebelumnya, jadi peluang angka pada lemparan keenam tetap $\frac{1}{2}$, asalkan koinnya seimbang.

Yang benar adalah ini: jika koin dilempar **sangat banyak** kali, proporsi angka akan mendekati $\frac{1}{2}$. Itu terjadi karena lima lemparan awal menjadi bagian yang sangat kecil dari keseluruhan, bukan karena koin membalas hasil sebelumnya.

## Coba sendiri

1. Satu dadu dilempar. Berapa peluang muncul bilangan prima?
2. Satu dadu dilempar dua kali. Berapa peluang muncul paling sedikit satu angka 6?
3. Sebuah kantong berisi 4 bola merah dan 6 bola putih. Dua bola diambil tanpa dikembalikan. Berapa peluang keduanya putih?

## Kunci jawaban

1. $\frac{1}{2}$, karena bilangan primanya $2, 3, 5$
2. $\frac{11}{36}$
3. $\frac{1}{3}$
