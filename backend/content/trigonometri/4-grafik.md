Bayangkan kamu naik bianglala. Tinggimu naik, turun, lalu naik lagi dengan pola yang sama di setiap putaran. Gerak berulang seperti ini bisa digambarkan dengan sinus dan kosinus.

Mulai pelajaran ini, sudut kita tulis dalam radian dan kita beri nama $x$, seperti masukan fungsi lainnya.

## Bentuk dasar $y = \sin x$

Ikuti koordinat $y$ ketika titik mengelilingi lingkaran satuan:

$$
\begin{array}{c|ccccc}
x & 0 & \frac{\pi}{2} & \pi & \frac{3\pi}{2} & 2\pi \\ \hline
\sin x & 0 & 1 & 0 & -1 & 0
\end{array}
$$

Hubungkan titik-titik itu dengan kurva mulus dan kamu mendapat satu gelombang. Setelah $2\pi$, polanya berulang. Panjang satu pola disebut **periode**.

Grafik $y = \cos x$ berbentuk sama, tetapi dimulai dari puncak karena $\cos 0 = 1$. Grafik kosinus adalah grafik sinus yang digeser ke kiri sejauh $\frac{\pi}{2}$:

$$\cos x = \sin\left(x + \frac{\pi}{2}\right)$$

![Grafik sin x dan cos x dari 0 sampai 2π. Sinus dimulai dari 0, kosinus dimulai dari puncaknya di 1.](/diagrams/grafik-sinus-kosinus.svg)

## Mengubah bentuk gelombang

Perhatikan bentuk umum berikut, dengan $b > 0$:

$$y = a \sin(bx) + d$$

- $|a|$ adalah **amplitudo**, yaitu jarak dari garis tengah ke puncak.
- $d$ menggeser garis tengah ke atas atau ke bawah.
- $b$ mengatur seberapa cepat pola berulang. Periodenya $\frac{2\pi}{b}$.

Nilai terbesarnya $d + |a|$ dan nilai terkecilnya $d - |a|$.

**Hati-hati:** $b$ yang lebih besar membuat periode lebih **pendek**. Pada $y = \sin 2x$, periodenya $\pi$, bukan $4\pi$.

## Kembali ke bianglala

Sebuah bianglala berjari-jari 10 meter, porosnya 12 meter di atas tanah, dan satu putaran memakan waktu 60 detik. Kamu mulai dihitung saat berada setinggi poros dan sedang bergerak naik.

- Garis tengahnya $d = 12$.
- Amplitudonya $a = 10$.
- Periodenya 60 detik, sehingga $b = \frac{2\pi}{60} = \frac{\pi}{30}$.

Tinggimu setelah $t$ detik adalah

$$h(t) = 12 + 10 \sin\left(\frac{\pi t}{30}\right)$$

Coba $t = 15$, yaitu seperempat putaran: $h(15) = 12 + 10 \sin\frac{\pi}{2} = 22$ meter. Itu memang titik tertinggi. Titik terendahnya $12 - 10 = 2$ meter.

![Grafik tinggi di bianglala selama 60 detik: mulai 12 meter, puncak 22 meter pada detik ke-15, dan titik terendah 2 meter pada detik ke-45.](/diagrams/grafik-bianglala.svg)

## Mengapa radian?

Dalam radian, kemiringan grafik $y = \sin x$ tepat di $x = 0$ adalah $1$. Berkat itu, turunan $\sin x$ di kalkulus adalah $\cos x$, tanpa pengali tambahan. Dalam derajat, hasilnya tidak serapi itu.

## Coba sendiri

1. Tentukan amplitudo dan periode $y = 3 \sin 2x$.
2. Tentukan nilai terbesar dan terkecil $y = 2 \cos x + 5$.
3. Tentukan periode $y = \sin\frac{x}{2}$.

## Kunci jawaban

1. Amplitudo $3$, periode $\pi$
2. Terbesar $7$, terkecil $3$
3. $4\pi$
