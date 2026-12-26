Dari sebuah persimpangan, dua jalan lurus membentuk sudut $60^\circ$. Rumahmu 5 km dari persimpangan di jalan pertama, dan sekolahmu 8 km di jalan kedua. Berapa jarak lurus dari rumah ke sekolah?

![Dari persimpangan, rumah berjarak 5 km dan sekolah 8 km dengan sudut 60 derajat di antaranya. Jarak rumah ke sekolah belum diketahui.](/diagrams/rumah-sekolah.svg)

Segitiganya tidak siku-siku, jadi teorema Pythagoras tidak bisa langsung dipakai. Untuk segitiga sembarang, ada dua aturan yang membantu.

Kita pakai kesepakatan ini: sisi $a$ berada di hadapan sudut $A$, sisi $b$ di hadapan $B$, dan sisi $c$ di hadapan $C$.

![Segitiga ABC. Sisi a berada di hadapan sudut A, sisi b di hadapan sudut B, dan sisi c di hadapan sudut C.](/diagrams/segitiga-abc.svg)

## Aturan kosinus

$$c^2 = a^2 + b^2 - 2ab\cos C$$

Sudut $C$ adalah sudut yang diapit oleh sisi $a$ dan $b$. Untuk soal tadi:

$$c^2 = 5^2 + 8^2 - 2 \cdot 5 \cdot 8 \cdot \cos 60^\circ$$

$$c^2 = 25 + 64 - 40 = 49$$

Jadi, jaraknya $7$ km.

Jika $C = 90^\circ$, maka $\cos C = 0$ dan rumusnya menjadi $c^2 = a^2 + b^2$. Teorema Pythagoras ternyata kasus khusus dari aturan kosinus.

Aturan ini juga bisa dipakai untuk mencari sudut jika ketiga sisinya diketahui:

$$\cos C = \frac{a^2 + b^2 - c^2}{2ab}$$

## Aturan sinus

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$$

Pakai aturan ini jika kamu mengetahui satu sisi beserta sudut di hadapannya. Misalkan $A = 30^\circ$, $B = 45^\circ$, dan $a = 10$:

$$b = \frac{a \sin B}{\sin A} = \frac{10 \cdot \frac{\sqrt{2}}{2}}{\frac{1}{2}} = 10\sqrt{2} \approx 14{,}1$$

## Memilih aturan

- Diketahui dua sisi dan **sudut yang diapitnya**: aturan kosinus.
- Diketahui **ketiga sisi**: aturan kosinus.
- Diketahui **dua sudut dan satu sisi**: aturan sinus.

**Hati-hati:** jika aturan sinus dipakai untuk mencari sudut, bisa ada dua kemungkinan. Dari $\sin B = \frac{1}{2}$, sudutnya $30^\circ$ atau $150^\circ$. Periksa apakah jumlah ketiga sudut masih bisa $180^\circ$.

## Luas tanpa tinggi

Jika dua sisi dan sudut yang diapitnya diketahui, luas segitiga adalah

$$L = \frac{1}{2} ab \sin C$$

Untuk segitiga rumah, sekolah, dan persimpangan:

$$L = \frac{1}{2} \cdot 5 \cdot 8 \cdot \frac{\sqrt{3}}{2} = 10\sqrt{3} \approx 17{,}3 \text{ km}^2$$

## Coba sendiri

1. Pada sebuah segitiga, $A = 45^\circ$, $B = 60^\circ$, dan $a = 6$. Berapa $b$?
2. Dua sisi segitiga panjangnya 3 dan 5, dan sudut yang diapitnya $120^\circ$. Berapa panjang sisi ketiga?
3. Berapa luas segitiga dengan sisi 6 cm dan 10 cm yang mengapit sudut $30^\circ$?

## Kunci jawaban

1. $3\sqrt{6} \approx 7{,}3$
2. $7$
3. $15$ cm persegi
