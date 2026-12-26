Pada segitiga siku-siku, sudut $\theta$ selalu di antara $0^\circ$ dan $90^\circ$. Lalu apa arti $\sin 150^\circ$? Tidak ada segitiga siku-siku dengan sudut sebesar itu. Kita membutuhkan definisi yang lebih luas.

## Definisi yang baru

Gambar lingkaran berjari-jari 1 dengan pusat di titik $(0, 0)$. Ini disebut **lingkaran satuan**. Mulai dari titik $(1, 0)$, lalu berputar sebesar $\theta$ berlawanan arah jarum jam. Titik tempat kita berhenti memiliki koordinat

$$(x, y) = (\cos\theta, \sin\theta)$$

![Lingkaran satuan dengan sudut θ dari titik (1, 0). Titik akhirnya berkoordinat (cos θ, sin θ).](/diagrams/lingkaran-satuan.svg)

Jadi, kosinus adalah koordinat $x$ dan sinus adalah koordinat $y$. Untuk sudut lancip, hasilnya sama dengan definisi segitiga, karena sisi miringnya adalah jari-jari yang panjangnya 1.

Tangen tetap perbandingan keduanya:

$$\tan\theta = \frac{\sin\theta}{\cos\theta}$$

## Sudut di sumbu

Dari koordinat titiknya, kita bisa langsung membaca:

$$
\begin{array}{c|cccc}
\theta & 0^\circ & 90^\circ & 180^\circ & 270^\circ \\ \hline
\cos\theta & 1 & 0 & -1 & 0 \\
\sin\theta & 0 & 1 & 0 & -1
\end{array}
$$

Di $90^\circ$ dan $270^\circ$ nilai kosinusnya nol, sehingga tangen **tidak terdefinisi** di sana.

## Tanda di setiap kuadran

Tanda sinus dan kosinus mengikuti tanda koordinat $y$ dan $x$:

$$
\begin{array}{c|cccc}
\text{kuadran} & \text{I} & \text{II} & \text{III} & \text{IV} \\ \hline
\sin\theta & + & + & - & - \\
\cos\theta & + & - & - & + \\
\tan\theta & + & - & + & -
\end{array}
$$

## Sudut acuan

**Sudut acuan** adalah sudut lancip antara posisi akhir dan sumbu $x$. Nilai sinus dan kosinus suatu sudut sama dengan nilai pada sudut acuannya, hanya tandanya yang mungkin berbeda.

- Kuadran II: sudut acuannya $180^\circ - \theta$
- Kuadran III: sudut acuannya $\theta - 180^\circ$
- Kuadran IV: sudut acuannya $360^\circ - \theta$

Sekarang kita bisa menjawab pertanyaan di awal. Sudut $150^\circ$ ada di kuadran II dengan sudut acuan $30^\circ$. Di sana sinus positif dan kosinus negatif.

![Sudut 150 derajat pada lingkaran satuan. Sudut acuannya 30 derajat terhadap sumbu x negatif, dan titiknya (−√3/2, 1/2).](/diagrams/sudut-acuan.svg)

Jadi:

$$\sin 150^\circ = \sin 30^\circ = \frac{1}{2}$$

$$\cos 150^\circ = -\cos 30^\circ = -\frac{\sqrt{3}}{2}$$

**Hati-hati:** sudut acuan selalu diukur ke sumbu $x$, bukan ke sumbu $y$.

## Batas nilainya

Titik pada lingkaran satuan tidak pernah lebih jauh dari 1 ke arah mana pun. Karena itu, untuk semua sudut berlaku

$$-1 \le \sin\theta \le 1 \quad \text{dan} \quad -1 \le \cos\theta \le 1$$

Jika hitunganmu menghasilkan $\sin\theta = 1{,}4$, pasti ada langkah yang salah.

## Coba sendiri

Tentukan nilai berikut tanpa kalkulator.

1. $\sin 210^\circ$
2. $\cos 300^\circ$
3. $\tan 135^\circ$

## Kunci jawaban

1. $-\frac{1}{2}$
2. $\frac{1}{2}$
3. $-1$
