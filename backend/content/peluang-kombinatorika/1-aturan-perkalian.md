Sebuah warung menyediakan 3 pilihan lauk dan 2 pilihan sayur. Kamu memilih satu lauk dan satu sayur. Ada berapa menu yang berbeda?

![Diagram pohon menu. Dari 3 lauk masing-masing bercabang ke 2 sayur, sehingga ada 6 menu.](/diagrams/pohon-menu.svg)

Setiap lauk bisa dipasangkan dengan 2 sayur, jadi ada $3 \cdot 2 = 6$ menu. Jika warung itu juga menyediakan 4 minuman, setiap menu bercabang lagi menjadi 4, sehingga totalnya $6 \cdot 4 = 24$.

## Aturan perkalian

Jika langkah pertama punya $m$ pilihan, dan untuk **setiap** pilihan itu langkah kedua punya $n$ pilihan, keduanya bisa dilakukan dengan

$$m \cdot n$$

cara. Aturan ini berlaku juga untuk tiga langkah atau lebih.

PIN enam angka memiliki 10 pilihan untuk setiap tempat, jadi banyaknya $10^6 = 1.000.000$.

## Jika pilihannya berkurang

Berapa banyak PIN empat angka yang semua angkanya berbeda? Angka yang sudah dipakai tidak boleh dipakai lagi:

![Empat tempat untuk PIN dengan angka berbeda. Pilihannya 10, 9, 8, lalu 7.](/diagrams/empat-angka.svg)

$$10 \cdot 9 \cdot 8 \cdot 7 = 5040$$

Isi dulu tempat yang paling dibatasi. Untuk bilangan **genap** tiga angka yang berbeda dari angka 1 sampai 5, angka satuannya harus $2$ atau $4$. Ada 2 pilihan untuk satuan, lalu 4 dan 3 pilihan untuk dua tempat lainnya: $2 \cdot 4 \cdot 3 = 24$.

## Kapan menjumlahkan?

Untuk pergi ke kota sebelah, ada 3 jadwal kereta dan 5 jadwal bus. Kamu hanya memakai salah satunya, jadi ada $3 + 5 = 8$ pilihan.

- Melakukan langkah pertama **lalu** langkah kedua: kalikan.
- Memilih kelompok pertama **atau** kelompok kedua, tanpa ada yang sama: jumlahkan.

**Hati-hati:** jangan hanya melihat kata "dan" atau "atau" di soal. Tanyakan apakah pilihannya terjadi bersama-sama atau saling menggantikan.

## Menghitung dari kebalikannya

Berapa banyak PIN empat angka yang memuat paling sedikit satu angka 7? Mendaftar semua kasusnya panjang. Lebih mudah menghitung yang **tidak** memuat angka 7, lalu menguranginya dari semua PIN:

$$10^4 - 9^4 = 10.000 - 6561 = 3439$$

## Coba sendiri

1. Kamu punya 5 kaus, 3 celana, dan 2 pasang sepatu. Ada berapa setelan yang berbeda?
2. Berapa banyak bilangan tiga angka berbeda yang bisa disusun dari angka 1 sampai 5?
3. Berapa banyak bilangan genap tiga angka dari angka 1 sampai 5, jika angkanya boleh berulang?

## Kunci jawaban

1. $30$
2. $60$
3. $50$
