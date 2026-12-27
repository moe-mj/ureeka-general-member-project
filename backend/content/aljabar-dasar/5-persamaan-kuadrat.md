Sebuah taman berbentuk persegi panjang. Panjangnya 3 meter lebih dari lebarnya, dan luasnya 40 meter persegi. Berapa ukurannya?

Jika lebarnya $x$ meter, panjangnya $x + 3$ meter:

$$x(x + 3) = 40$$

![Taman persegi panjang dengan lebar x dan panjang x + 3. Luas seluruhnya 40 meter persegi.](/diagrams/taman.svg)

Setelah kurungnya dibuka dan semua suku dikumpulkan di satu ruas, kita mendapat

$$x^2 + 3x - 40 = 0$$

Persamaan dengan pangkat tertinggi dua seperti ini disebut **persamaan kuadrat**. Bentuk umumnya $ax^2 + bx + c = 0$ dengan $a \ne 0$.

## Menyelesaikan dengan memfaktorkan

Jika hasil kali dua bilangan adalah nol, paling sedikit salah satunya nol. Karena itu, kita memfaktorkan ruas kiri:

$$(x + 8)(x - 5) = 0$$

Artinya $x + 8 = 0$ atau $x - 5 = 0$, sehingga $x = -8$ atau $x = 5$.

Lebar taman tidak mungkin negatif, jadi $x = 5$. Ukuran taman itu $5 \times 8$ meter. Selalu cocokkan jawaban dengan cerita soalnya.

**Hati-hati:** cara ini hanya berlaku jika satu ruasnya nol. Dari $x(x + 3) = 40$ kita tidak boleh menyimpulkan $x = 40$.

## Jika tidak ada suku $x$

Untuk $x^2 = 49$, tarik akar kedua ruas. Ingat bahwa ada dua jawaban:

$$x = 7 \quad \text{atau} \quad x = -7$$

## Jangan membagi dengan $x$

Pada $x^2 = 5x$, membagi kedua ruas dengan $x$ hanya menghasilkan $x = 5$. Satu jawaban hilang, karena $x$ mungkin bernilai nol. Kumpulkan dulu di satu ruas:

$$x^2 - 5x = x(x - 5) = 0$$

Jawabannya $x = 0$ atau $x = 5$.

## Rumus kuadrat

Tidak semua bentuk mudah difaktorkan. Rumus berikut berlaku untuk semua persamaan kuadrat:

$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

Contohnya $x^2 - 4x + 1 = 0$, dengan $a = 1$, $b = -4$, dan $c = 1$:

$$x = \frac{4 \pm \sqrt{16 - 4}}{2} = \frac{4 \pm 2\sqrt{3}}{2} = 2 \pm \sqrt{3}$$

## Berapa banyak jawabannya?

Bagian di dalam akar disebut **diskriminan**, $D = b^2 - 4ac$:

- $D > 0$: ada dua jawaban real yang berbeda.
- $D = 0$: ada satu jawaban real.
- $D < 0$: tidak ada jawaban real, karena akar bilangan negatif bukan bilangan real.

![Tiga parabola. Untuk D > 0 kurvanya memotong sumbu x di dua titik, untuk D = 0 menyinggung di satu titik, dan untuk D < 0 tidak menyentuh sumbu x.](/diagrams/diskriminan.svg)

Contohnya, $x^2 + 2x + 5 = 0$ memiliki $D = 4 - 20 = -16$, jadi tidak ada jawaban real.

## Coba sendiri

1. Selesaikan $x^2 - 9x + 20 = 0$.
2. Selesaikan $x^2 = 6x$.
3. Selesaikan $2x^2 + 3x - 1 = 0$ dengan rumus kuadrat.

## Kunci jawaban

1. $x = 4$ atau $x = 5$
2. $x = 0$ atau $x = 6$
3. $x = \frac{-3 \pm \sqrt{17}}{4}$
