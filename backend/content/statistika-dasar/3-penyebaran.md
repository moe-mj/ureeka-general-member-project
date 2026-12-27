Kamu bisa naik angkot jalur A atau jalur B. Selama lima hari, kamu mencatat lama menunggu dalam menit:

$$\text{A: } 6, \; 7, \; 7, \; 7, \; 8$$

$$\text{B: } 3, \; 5, \; 7, \; 9, \; 11$$

Rata-rata keduanya sama, yaitu 7 menit. Namun, jalur A jauh lebih bisa diandalkan. Rata-rata saja tidak menunjukkan perbedaan ini. Kita juga perlu mengukur **penyebaran**.

![Lama menunggu jalur A rapat di antara 6 dan 8 menit, sedangkan jalur B tersebar dari 3 sampai 11 menit. Rata-rata keduanya 7 menit.](/diagrams/menunggu-angkot.svg)

## Jangkauan

Ukuran paling sederhana adalah **jangkauan**, yaitu data terbesar dikurangi data terkecil:

- Jalur A: $8 - 6 = 2$
- Jalur B: $11 - 3 = 8$

Jangkauan mudah dihitung, tetapi hanya memakai dua data. Satu nilai ekstrem sudah cukup untuk mengubahnya.

## Varians

**Varians** melihat seberapa jauh setiap data dari rata-ratanya. Untuk jalur B, dengan rata-rata 7:

$$
\begin{array}{c|ccccc}
\text{data} & 3 & 5 & 7 & 9 & 11 \\ \hline
\text{simpangan} & -4 & -2 & 0 & 2 & 4 \\
\text{kuadrat} & 16 & 4 & 0 & 4 & 16
\end{array}
$$

Jumlah simpangannya selalu nol, karena nilai positif dan negatif saling menghapus. Itulah alasan kita mengkuadratkannya dulu. Varians adalah rata-rata dari kuadrat simpangan:

$$\sigma^2 = \frac{16 + 4 + 0 + 4 + 16}{5} = 8$$

## Simpangan baku

Satuan varians adalah menit kuadrat, yang sulit dibayangkan. Ambil akarnya untuk kembali ke menit. Hasilnya disebut **simpangan baku** atau standar deviasi:

$$\sigma = \sqrt{8} \approx 2{,}83$$

Untuk jalur A, variansnya $\frac{1 + 0 + 0 + 0 + 1}{5} = 0{,}4$ dan simpangan bakunya sekitar $0{,}63$. Makin kecil simpangan baku, makin rapat data di sekitar rata-ratanya.

## Dibagi $n$ atau $n - 1$?

Rumus di atas membagi dengan $n$ karena kita menganggap kelima hari itu sebagai seluruh data. Jika datanya hanya **sampel** untuk memperkirakan populasi yang lebih besar, bagi dengan $n - 1$:

$$s^2 = \frac{40}{5 - 1} = 10$$

Data sampel cenderung lebih dekat ke rata-ratanya sendiri daripada ke rata-rata populasi. Pembagi yang lebih kecil mengoreksi hal itu. Kalkulator dan lembar kerja biasanya menyediakan keduanya, jadi perhatikan mana yang kamu pakai.

## Jika semua data diubah

- Menambah bilangan yang sama ke semua data **tidak mengubah** simpangan baku, karena jarak antardata tetap.
- Mengalikan semua data dengan $k$ membuat simpangan baku dikali $|k|$.

## Coba sendiri

1. Tentukan jangkauan dari $4, 9, 6, 15$.
2. Tentukan varians dan simpangan baku dari $2, 4, 6$ sebagai populasi.
3. Semua nilai ulangan di kelas ditambah 5 poin. Apa yang terjadi pada rata-rata dan simpangan bakunya?

## Kunci jawaban

1. $11$
2. Varians $\frac{8}{3} \approx 2{,}67$ dan simpangan baku sekitar $1{,}63$
3. Rata-ratanya naik 5, simpangan bakunya tetap
