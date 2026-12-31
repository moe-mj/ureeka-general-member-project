Delapan pelari bertanding di final. Ada berapa kemungkinan pemenang emas, perak, dan perunggu?

![Podium juara. Emas memiliki 8 kemungkinan, perak 7, dan perunggu 6.](/diagrams/podium.svg)

Emas bisa diraih 8 orang. Setelah itu tersisa 7 orang untuk perak dan 6 orang untuk perunggu:

$$8 \cdot 7 \cdot 6 = 336$$

## Urutan yang berbeda, hasil yang berbeda

Susunan yang **memperhatikan urutan** disebut **permutasi**. Ani emas dan Budi perak tidak sama dengan Budi emas dan Ani perak.

## Faktorial

Jika kedelapan pelari diurutkan semuanya, banyaknya $8 \cdot 7 \cdot 6 \cdots 2 \cdot 1$. Perkalian ini ditulis $8!$, dibaca "delapan faktorial":

$$n! = n \cdot (n-1) \cdot (n-2) \cdots 2 \cdot 1$$

Nilainya cepat membesar: $5! = 120$, sedangkan $10! = 3.628.800$. Kita juga menetapkan $0! = 1$, karena hanya ada satu cara menyusun nol benda.

## Rumus permutasi

Banyak cara mengurutkan $r$ benda dari $n$ benda yang berbeda adalah

$${}_nP_r = \frac{n!}{(n-r)!}$$

Untuk podium tadi, ${}_8P_3 = \frac{8!}{5!}$. Bagian $5 \cdot 4 \cdot 3 \cdot 2 \cdot 1$ tercoret, dan yang tersisa $8 \cdot 7 \cdot 6$.

## Jika ada yang sama

Berapa susunan huruf yang bisa dibuat dari kata KATAK? Jika kelima hurufnya berbeda, ada $5! = 120$ susunan. Namun, menukar kedua K tidak menghasilkan susunan baru, begitu juga kedua A. Setiap susunan terhitung $2! \cdot 2!$ kali, jadi

$$\frac{5!}{2! \cdot 2!} = \frac{120}{4} = 30$$

**Hati-hati:** bagilah dengan faktorial banyaknya huruf yang sama, bukan dengan banyaknya huruf itu. Untuk tiga huruf yang sama, pembaginya $3! = 6$, bukan $3$.

## Duduk melingkar

Empat orang duduk mengelilingi meja bundar. Jika semua orang bergeser satu kursi, siapa di sebelah siapa tidak berubah, jadi susunannya dianggap sama:

![Dua meja bundar dengan empat orang. Meja kedua adalah meja pertama yang diputar seperempat putaran, jadi susunannya sama.](/diagrams/meja-bundar.svg)

Setiap susunan terhitung 4 kali, sekali untuk setiap putaran. Banyak susunan yang berbeda adalah $\frac{4!}{4} = 3! = 6$. Untuk $n$ orang, banyaknya $(n-1)!$

## Coba sendiri

1. Hitung $\frac{7!}{5!}$.
2. Dari 10 orang akan dipilih ketua, sekretaris, dan bendahara. Ada berapa kemungkinan?
3. Berapa susunan huruf yang bisa dibuat dari kata KAKAK?

## Kunci jawaban

1. $42$
2. $720$
3. $10$
