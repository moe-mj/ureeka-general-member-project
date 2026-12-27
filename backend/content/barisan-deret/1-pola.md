Susun segitiga dari batang korek api. Satu segitiga memerlukan 3 batang. Segitiga kedua ditempelkan di sampingnya, jadi cukup menambah 2 batang. Berapa batang yang diperlukan untuk 50 segitiga?

![Satu, dua, dan tiga segitiga berjajar dari korek api, memerlukan 3, 5, dan 7 batang.](/diagrams/korek-api.svg)

Menggambar 50 segitiga terlalu lama. Lebih baik kita cari polanya:

$$3, \; 5, \; 7, \; 9, \; \dots$$

## Barisan dan suku

Daftar bilangan yang berurutan seperti ini disebut **barisan**. Setiap bilangannya disebut **suku**. Suku ke-$n$ ditulis $U_n$, jadi di sini $U_1 = 3$, $U_2 = 5$, dan $U_3 = 7$.

## Rumus suku ke-n

Segitiga pertama memerlukan 3 batang, dan setiap segitiga berikutnya menambah 2. Untuk $n$ segitiga, tambahannya terjadi $n - 1$ kali:

$$U_n = 3 + 2(n - 1) = 2n + 1$$

Jadi, 50 segitiga memerlukan $2 \cdot 50 + 1 = 101$ batang.

Periksa rumusnya dengan suku yang sudah diketahui: $U_1 = 3$ dan $U_3 = 7$. Cocok.

## Dua cara menyatakan barisan

- **Rumus langsung** menghitung suku mana pun dari nomornya, misalnya $U_n = 2n + 1$.
- **Rumus rekursif** menghitung suku dari suku sebelumnya, misalnya $U_1 = 3$ dan $U_n = U_{n-1} + 2$.

Rumus langsung lebih cepat untuk suku yang jauh. Rumus rekursif sering lebih mudah ditemukan.

## Barisan Fibonacci

Pada barisan ini, setiap suku adalah jumlah dua suku sebelumnya:

$$1, \; 1, \; 2, \; 3, \; 5, \; 8, \; 13, \; \dots$$

Rumus rekursifnya $U_n = U_{n-1} + U_{n-2}$, dengan $U_1 = U_2 = 1$. Persegi dengan sisi sebesar suku-sukunya bisa disusun rapat menjadi persegi panjang:

![Persegi dengan sisi 1, 1, 2, 3, 5, dan 8 tersusun rapat menjadi persegi panjang berukuran 13 kali 8.](/diagrams/persegi-fibonacci.svg)

## Beberapa suku saja belum cukup

Lanjutkan barisan $1, 2, 4, \dots$ Mungkin kamu menjawab $8$, karena setiap suku dikali 2. Namun, $7$ juga masuk akal, jika tambahannya $1$, lalu $2$, lalu $3$.

**Hati-hati:** beberapa suku pertama tidak menentukan satu pola saja. Untuk yakin, kita perlu tahu **aturannya**, seperti pada korek api: kita tahu mengapa selalu bertambah 2.

## Coba sendiri

1. Tentukan lima suku pertama dari $U_n = 3n - 1$.
2. Tentukan $U_{10}$ dari $U_n = n^2 + 1$.
3. Tentukan $U_5$ jika $U_1 = 2$ dan $U_n = 3U_{n-1} - 1$.

## Kunci jawaban

1. $2, 5, 8, 11, 14$
2. $101$
3. $122$
