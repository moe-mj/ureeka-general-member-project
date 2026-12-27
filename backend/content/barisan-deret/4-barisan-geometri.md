Kamu mengirim pesan kepada 3 teman. Masing-masing meneruskannya kepada 3 orang baru, dan begitu seterusnya. Berapa orang yang menerima pesan itu pada putaran ke-10?

![Satu orang mengirim pesan kepada 3 orang, lalu masing-masing meneruskan kepada 3 orang baru, sehingga ada 9 penerima di putaran kedua.](/diagrams/pesan-berantai.svg)

$$3, \; 9, \; 27, \; 81, \; \dots$$

## Rasio yang tetap

Di sini selisihnya tidak tetap, tetapi **perbandingannya** tetap. Setiap suku adalah suku sebelumnya dikali 3. Barisan seperti ini disebut **barisan geometri**, dan pengalinya disebut **rasio**:

$$r = \frac{U_n}{U_{n-1}}$$

Suku pertama dan rasionya tidak boleh nol.

## Rumusnya

Dari suku pertama ke suku ke-$n$, kita mengalikan dengan $r$ sebanyak $n - 1$ kali:

$$U_n = a \cdot r^{n-1}$$

Untuk pesan tadi, $a = 3$ dan $r = 3$:

$$U_{10} = 3 \cdot 3^9 = 3^{10} = 59.049$$

Kenyataannya pasti lebih sedikit, karena orang mulai menerima pesan yang sama dua kali. Rumus ini menganggap semua penerimanya baru.

## Rasio di antara 0 dan 1

Sebuah bola dijatuhkan dari ketinggian 2 meter. Setiap kali memantul, tingginya 80% dari sebelumnya:

![Bola dijatuhkan dari 2 meter. Tinggi pantulannya berturut-turut 1,6 meter, 1,28 meter, dan 1,02 meter.](/diagrams/bola-memantul.svg)

Tinggi pantulan pertama $a = 2 \cdot 0{,}8 = 1{,}6$ meter dan $r = 0{,}8$. Pantulan kelima:

$$U_5 = 1{,}6 \cdot 0{,}8^4 \approx 0{,}66 \text{ meter}$$

**Hati-hati:** tentukan dulu apa yang dimaksud suku pertama. Jika 2 meter dianggap suku pertama, pantulan kelima adalah suku ke-6.

## Rasio negatif

Jika $r$ negatif, tandanya berganti-ganti. Dengan $a = 5$ dan $r = -2$:

$$5, \; -10, \; 20, \; -40, \; \dots$$

## Dari dua suku yang diketahui

Diketahui $U_2 = 6$ dan $U_5 = 48$. Ada 3 langkah di antaranya:

$$r^3 = \frac{48}{6} = 8 \quad \Rightarrow \quad r = 2$$

Lalu $a = \frac{6}{2} = 3$.

Jika jumlah langkahnya **genap**, mungkin ada dua rasio. Dari $r^2 = 9$, rasionya bisa $3$ atau $-3$.

## Aritmetika atau geometri?

- Hitung **selisih** suku berurutan. Jika tetap, barisannya aritmetika.
- Hitung **perbandingan** suku berurutan. Jika tetap, barisannya geometri.
- Jika keduanya tidak tetap, barisannya bukan salah satu dari keduanya. Contohnya $1, 4, 9, 16$.

## Coba sendiri

1. Tentukan $U_7$ dari $5, 10, 20, \dots$
2. Diketahui $U_3 = 18$, $U_5 = 162$, dan rasionya positif. Tentukan $r$ dan $a$.
3. Tentukan $U_6$ dari $81, 27, 9, \dots$

## Kunci jawaban

1. $320$
2. $r = 3$ dan $a = 2$
3. $\frac{1}{3}$
