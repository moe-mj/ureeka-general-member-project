Baris terdepan sebuah bioskop memiliki 20 kursi. Setiap baris di belakangnya memiliki 4 kursi lebih banyak. Berapa kursi di baris ke-15?

$$20, \; 24, \; 28, \; 32, \; \dots$$

## Beda yang tetap

Barisan yang selisih suku berurutannya selalu sama disebut **barisan aritmetika**. Selisih itu disebut **beda**, ditulis $b$:

$$b = U_n - U_{n-1}$$

Suku pertamanya ditulis $a$. Di bioskop tadi, $a = 20$ dan $b = 4$.

Bedanya boleh negatif. Barisan $50, 47, 44, \dots$ memiliki $b = -3$.

## Rumusnya

Untuk sampai ke suku ke-$n$ dari suku pertama, kita melangkah $n - 1$ kali:

$$U_n = a + (n - 1)b$$

Untuk baris ke-15:

$$U_{15} = 20 + 14 \cdot 4 = 76$$

**Hati-hati:** pengalinya $n - 1$, bukan $n$. Suku pertama belum mendapat tambahan sama sekali.

## Mencari nomor suku

Baris ke berapa yang memiliki 100 kursi?

$$20 + (n - 1) \cdot 4 = 100$$

$$(n - 1) \cdot 4 = 80 \quad \Rightarrow \quad n = 21$$

Jika hasil $n$ bukan bilangan bulat positif, bilangan itu tidak ada dalam barisan.

## Dari dua suku yang diketahui

Diketahui $U_3 = 11$ dan $U_8 = 31$. Dari suku ke-3 ke suku ke-8 ada 5 langkah, dan nilainya bertambah 20:

$$b = \frac{31 - 11}{8 - 3} = 4$$

Lalu mundur dua langkah dari $U_3$ untuk mendapat $a = 11 - 2 \cdot 4 = 3$.

## Hubungannya dengan garis lurus

Gambar nomor suku di sumbu mendatar dan nilainya di sumbu tegak. Untuk barisan $3, 7, 11, 15, \dots$, titik-titiknya berada pada satu garis:

![Titik-titik barisan 3, 7, 11, 15, 19, dan 23 berada pada satu garis lurus. Setiap langkah ke kanan naik 4.](/diagrams/titik-aritmetika.svg)

Beda berperan seperti kemiringan garis. Namun, barisan hanya memiliki titik di $n = 1, 2, 3, \dots$ Tidak ada suku ke-$2{,}5$.

## Coba sendiri

1. Tentukan $U_{20}$ dari $5, 8, 11, \dots$
2. Diketahui $U_4 = 18$ dan $U_{10} = 42$. Tentukan $a$ dan $b$.
3. Ada berapa kelipatan 7 di antara 1 dan 100?

## Kunci jawaban

1. $62$
2. $a = 6$ dan $b = 4$
3. $14$, dari $7$ sampai $98$
