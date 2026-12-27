Makan setengah kue. Lalu makan setengah dari sisanya. Lalu setengah dari sisanya lagi, dan terus begitu tanpa berhenti. Apakah kamu akan makan kue yang tak hingga banyaknya?

Tentu tidak. Kuenya hanya satu:

$$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots = 1$$

![Persegi dengan luas 1 dibagi menjadi bagian 1/2, 1/4, 1/8, 1/16, dan seterusnya. Semua bagian mengisi persegi itu.](/diagrams/persegi-setengah.svg)

Sukunya tak hingga banyak, tetapi jumlahnya bilangan biasa.

## Apa artinya menjumlahkan tanpa henti

Kita tidak bisa benar-benar menjumlahkan tak hingga suku. Yang kita lihat adalah **jumlah sebagiannya**:

$$\frac{1}{2}, \; \frac{3}{4}, \; \frac{7}{8}, \; \frac{15}{16}, \; \dots$$

![Jumlah sebagian 0,5, lalu 0,75, lalu 0,875, dan seterusnya semakin dekat ke garis 1.](/diagrams/jumlah-sebagian.svg)

Nilainya mendekati $1$ sedekat yang kita mau. Bilangan yang didekati itulah yang disebut jumlah deretnya. Deret seperti ini disebut **konvergen**. Jika jumlah sebagiannya tidak mendekati satu bilangan, deretnya **divergen**.

## Rumusnya

Mulai dari jumlah $n$ suku deret geometri:

$$S_n = \frac{a(1 - r^n)}{1 - r}$$

Jika $|r| < 1$, nilai $r^n$ makin dekat ke nol ketika $n$ membesar. Yang tersisa

$$S = \frac{a}{1 - r} \quad \text{untuk } |r| < 1$$

Untuk kue tadi, $a = \frac{1}{2}$ dan $r = \frac{1}{2}$, sehingga $S = \frac{1/2}{1/2} = 1$.

**Hati-hati:** periksa $|r| < 1$ sebelum memakai rumus ini. Untuk $1 + 2 + 4 + \dots$, rumusnya memberi $-1$, yang jelas salah. Deret itu divergen.

## Total jarak bola

Bola di pelajaran keempat dijatuhkan dari 2 meter dan selalu memantul 80% dari tinggi sebelumnya. Berapa jarak yang ditempuhnya sampai berhenti?

Setelah jatuh 2 meter, setiap pantulan ditempuh **dua kali**, naik dan turun:

$$2 + 2 \cdot (1{,}6 + 1{,}28 + \dots) = 2 + 2 \cdot \frac{1{,}6}{1 - 0{,}8}$$

$$= 2 + 2 \cdot 8 = 18 \text{ meter}$$

## Desimal berulang

Bilangan $0{,}777\dots$ sebenarnya deret geometri:

$$\frac{7}{10} + \frac{7}{100} + \frac{7}{1000} + \dots = \frac{7/10}{1 - 1/10} = \frac{7}{9}$$

Dengan cara yang sama, $0{,}999\dots = \frac{9/10}{9/10} = 1$. Keduanya bukan hampir sama, melainkan dua cara menulis bilangan yang sama.

## Suku yang mengecil belum tentu cukup

Perhatikan deret ini:

$$1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \dots$$

Sukunya mendekati nol, tetapi jumlahnya terus membesar tanpa batas. Deret ini bukan geometri, jadi rumus tadi tidak berlaku. Agar sebuah deret konvergen, sukunya memang harus mendekati nol, tetapi itu saja belum menjamin.

Gagasan tentang nilai yang didekati ini disebut **limit**, dan menjadi dasar seluruh kalkulus.

## Coba sendiri

1. Hitung $12 + 4 + \frac{4}{3} + \dots$
2. Ubah $0{,}454545\dots$ menjadi pecahan.
3. Bola dijatuhkan dari 3 meter dan selalu memantul setengah dari tinggi sebelumnya. Berapa total jaraknya?

## Kunci jawaban

1. $18$
2. $\frac{5}{11}$
3. $9$ meter
