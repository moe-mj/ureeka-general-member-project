Di banyak pantai, air pasang besok datang sekitar 50 menit lebih lambat daripada hari ini. Jika kedua grafiknya digambar, bentuknya hampir sama. Grafik besok hanya bergeser ke kanan.

![Dua kurva tinggi air laut dengan bentuk yang sama. Kurva besok bergeser 50 menit ke kanan dari kurva hari ini.](/diagrams/pasang-surut.svg)

Jika $f(t)$ adalah tinggi air hari ini pada menit ke-$t$, tinggi air besok kira-kira $f(t - 50)$. Mengapa dikurangi, padahal bergeser ke kanan?

## Menggeser ke samping

Untuk mengetahui tinggi air besok pada menit ke-200, kita melihat hari ini pada menit ke-150. Jadi, masukannya dikurangi 50. Secara umum, untuk $h > 0$:

- $y = f(x - h)$ bergeser $h$ satuan ke **kanan**
- $y = f(x + h)$ bergeser $h$ satuan ke **kiri**

**Hati-hati:** arahnya berlawanan dengan tandanya. Puncak $y = (x - 3)^2$ berada di $x = 3$, bukan $x = -3$, karena di sanalah isi kurungnya nol.

## Menggeser ke atas dan ke bawah

Jika yang diubah keluarannya, arahnya sesuai dengan tandanya. Grafik $y = f(x) + k$ naik $k$ satuan jika $k$ positif, dan turun jika $k$ negatif.

Kedua geseran bisa digabung:

![Parabola y = x² digeser 3 satuan ke kanan dan 1 satuan ke atas menjadi y = (x − 3)² + 1. Puncaknya pindah dari (0, 0) ke (3, 1).](/diagrams/geser-parabola.svg)

Itulah sebabnya puncak $y = a(x - p)^2 + q$ berada di $(p, q)$.

## Mencerminkan

- $y = -f(x)$ mengubah tanda keluaran, jadi grafiknya dicerminkan terhadap **sumbu x**.
- $y = f(-x)$ mengubah tanda masukan, jadi grafiknya dicerminkan terhadap **sumbu y**.

![Grafik akar x di kanan atas. Grafik negatif akar x adalah cerminannya terhadap sumbu x, dan grafik akar dari negatif x adalah cerminannya terhadap sumbu y.](/diagrams/cermin-akar.svg)

## Meregangkan

Pada $y = a \cdot f(x)$, setiap tinggi dikalikan $a$. Jika $a = 2$, titik setinggi 3 menjadi setinggi 6. Titik di sumbu $x$ tidak berpindah, karena $2 \cdot 0 = 0$.

## Membaca beberapa perubahan sekaligus

Dari $y = x^2$ ke $y = -2(x - 1)^2 + 8$:

1. geser 1 ke kanan: $(x - 1)^2$
2. kalikan tingginya dengan 2: $2(x - 1)^2$
3. cerminkan terhadap sumbu $x$: $-2(x - 1)^2$
4. geser 8 ke atas: $-2(x - 1)^2 + 8$

Puncaknya di $(1, 8)$ dan parabolanya terbuka ke bawah.

Urutannya penting. Jika digeser 8 ke atas dulu lalu dicerminkan, geserannya ikut terbalik dan hasilnya $-2(x - 1)^2 - 8$.

## Coba sendiri

1. Grafik $y = x^2$ digeser 4 ke kiri dan 3 ke bawah. Apa persamaannya?
2. Titik $(2, 5)$ berada pada grafik $y = f(x)$. Titik mana yang pasti berada pada $y = f(x - 3) + 1$?
3. Di mana grafik $y = -\sqrt{x} + 2$ memotong sumbu $x$?

## Kunci jawaban

1. $y = (x + 4)^2 - 3$
2. $(5, 6)$
3. Di $(4, 0)$
