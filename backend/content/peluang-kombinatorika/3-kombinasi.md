Dari 5 sukarelawan, 3 orang dipilih untuk menjaga stan. Semua tugasnya sama. Ada berapa tim yang mungkin?

Jika urutannya penting, jawabannya ${}_5P_3 = 5 \cdot 4 \cdot 3 = 60$. Namun, tim Ani, Budi, dan Citra tetap tim yang sama walaupun disebut dengan urutan lain.

![Enam urutan huruf A, B, dan C semuanya menunjuk ke satu tim yang sama.](/diagrams/satu-tim.svg)

Setiap tim terhitung $3! = 6$ kali, jadi banyak timnya $\frac{60}{6} = 10$.

## Rumus kombinasi

Pilihan yang **tidak memperhatikan urutan** disebut **kombinasi**. Banyak cara memilih $r$ benda dari $n$ benda yang berbeda adalah

$${}_nC_r = \frac{n!}{r!\,(n-r)!}$$

Contohnya, ${}_5C_3 = \frac{5!}{3! \cdot 2!} = \frac{120}{12} = 10$.

## Permutasi atau kombinasi?

Tukarkan dua benda yang sudah terpilih, lalu lihat apakah hasilnya berubah.

- **Berubah:** pakai permutasi. Contohnya memilih ketua dan wakil, atau menyusun PIN.
- **Tidak berubah:** pakai kombinasi. Contohnya memilih anggota tim, atau mengambil bola sekaligus.

**Hati-hati:** kata "memilih" di soal belum menentukan. Memilih 3 pengurus dengan jabatan berbeda tetap permutasi.

## Jabat tangan

Enam orang bertemu, dan setiap pasang berjabat tangan sekali. Satu jabat tangan adalah satu pilihan 2 orang dari 6:

$${}_6C_2 = \frac{6 \cdot 5}{2} = 15$$

![Enam titik yang mewakili enam orang. Setiap pasang titik dihubungkan satu garis, jumlahnya 15.](/diagrams/jabat-tangan.svg)

## Memilih berarti menyisihkan

Memilih 3 orang untuk ikut sama saja dengan memilih 2 orang untuk tidak ikut. Karena itu

$${}_nC_r = {}_nC_{n-r}$$

Ini menghemat hitungan. Untuk ${}_{20}C_{18}$, hitung saja ${}_{20}C_2 = \frac{20 \cdot 19}{2} = 190$.

## Menggabungkan pilihan

Dari 4 putra dan 5 putri akan dibentuk tim berisi 2 putra dan 2 putri. Pilih putranya, **lalu** pilih putrinya, jadi hasilnya dikalikan:

$${}_4C_2 \cdot {}_5C_2 = 6 \cdot 10 = 60$$

## Coba sendiri

1. Hitung ${}_8C_3$.
2. Sepuluh tim bertanding, dan setiap pasang tim bertemu sekali. Ada berapa pertandingan?
3. Dari 6 putra dan 4 putri dipilih 3 orang. Berapa banyak pilihan yang memuat paling sedikit satu putri?

## Kunci jawaban

1. $56$
2. $45$
3. $100$, yaitu semua pilihan dikurangi yang seluruhnya putra: $120 - 20$
