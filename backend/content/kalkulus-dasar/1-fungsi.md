Misalkan tarif ojek adalah Rp10.000 di awal, lalu bertambah Rp2.500 untuk setiap kilometer. Begitu jaraknya diketahui, tarifnya pasti. Hubungan seperti ini disebut **fungsi**: setiap masukan menghasilkan tepat satu keluaran.

Jika $x$ adalah jarak dalam kilometer dan $f(x)$ adalah tarif dalam ribuan rupiah, maka

$$f(x) = 10 + 2{,}5x$$

Untuk jarak 4 km, $f(4) = 10 + 2{,}5 \cdot 4 = 20$, jadi tarifnya Rp20.000.

## Membaca notasi fungsi

Tulisan $f(x)$ dibaca "f dari x". Artinya bukan $f$ dikali $x$, melainkan hasil fungsi $f$ ketika masukannya $x$.

Untuk menghitungnya, ganti **setiap** $x$ dengan masukan yang diberikan. Contohnya, untuk $f(x) = x^2 - 2x + 3$:

$$f(3) = 3^2 - 2 \cdot 3 + 3 = 6$$

Masukannya juga boleh berupa bentuk aljabar. Gunakan tanda kurung supaya tidak ada suku yang hilang:

$$f(a+h) = (a+h)^2 - 2(a+h) + 3$$

Jika dijabarkan, hasilnya $a^2 + 2ah + h^2 - 2a - 2h + 3$. Bentuk $f(a+h)$ akan sering muncul saat kita membahas turunan.

**Hati-hati:** $f(a+h)$ umumnya tidak sama dengan $f(a) + h$. Yang ditambah $h$ adalah masukannya, bukan hasilnya.

## Masukan yang diperbolehkan

Himpunan semua masukan yang boleh dipakai disebut **daerah asal** atau domain. Untuk bilangan real, ada dua hal yang paling sering membatasinya:

- **Penyebut tidak boleh nol.** Pada $\frac{1}{x-3}$, nilai $x$ tidak boleh $3$.
- **Isi akar kuadrat tidak boleh negatif.** Pada $\sqrt{x-2}$, nilai $x$ harus memenuhi $x \ge 2$.

## Kemiringan garis

Grafik tarif ojek tadi berupa garis lurus. Seberapa curam garis itu diukur dengan **kemiringan** (gradien), yaitu perubahan keluaran dibagi perubahan masukan:

$$m = \frac{f(x_2) - f(x_1)}{x_2 - x_1}$$

Dari 2 km ke 6 km, tarif naik dari $15$ menjadi $25$, sehingga

$$m = \frac{25 - 15}{6 - 2} = 2{,}5$$

![Grafik tarif ojek berupa garis lurus. Dari 2 km ke 6 km, jarak bertambah 4 dan tarif bertambah 10 ribu rupiah.](/diagrams/tarif-ojek.svg)

Hasilnya sama dengan tarif per kilometer. Pada garis lurus, kemiringan selalu sama di mana pun kamu mengukurnya. Pada kurva, kemiringannya berubah dari satu titik ke titik lain. Cara mengukurnya adalah salah satu pertanyaan utama kalkulus.

## Coba sendiri

1. Jika $f(x) = 3x - 5$, berapa $f(4)$?
2. Jika $f(x) = x^2 + 1$, jabarkan $f(2+h)$.
3. Nilai $x$ mana yang tidak boleh dipakai pada $g(x) = \frac{1}{x+4}$?

## Kunci jawaban

1. $f(4) = 7$
2. $f(2+h) = 5 + 4h + h^2$
3. $x = -4$, karena penyebutnya menjadi nol
