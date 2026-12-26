Mencari turunan dengan limit selalu bisa dicoba, tetapi panjang. Dari definisi yang sama, kita bisa memperoleh beberapa aturan yang jauh lebih cepat dipakai.

## Aturan pangkat

$$\text{Jika } f(x) = x^n, \text{ maka } f'(x) = n x^{n-1}$$

Turunkan pangkatnya menjadi pengali, lalu kurangi pangkatnya satu. Contohnya, turunan $x^5$ adalah $5x^4$. Untuk $x^2$ kita mendapat $2x$, sama seperti hasil di pelajaran sebelumnya.

Aturan ini juga berlaku untuk pangkat negatif dan pecahan. Ubah dulu bentuknya menjadi pangkat:

$$\frac{1}{x^2} = x^{-2} \quad \Rightarrow \quad -2x^{-3} = -\frac{2}{x^3}$$

$$\sqrt{x} = x^{1/2} \quad \Rightarrow \quad \frac{1}{2}x^{-1/2} = \frac{1}{2\sqrt{x}}$$

## Konstanta dan penjumlahan

- Turunan konstanta adalah $0$, karena konstanta tidak berubah.
- Pengali konstan tetap ikut: turunan $4x^3$ adalah $4 \cdot 3x^2 = 12x^2$.
- Penjumlahan dan pengurangan diturunkan suku demi suku.

Jika digabungkan:

$$f(x) = 4x^3 - 5x^2 + 7x - 9$$

$$f'(x) = 12x^2 - 10x + 7$$

## Aturan hasil kali

Turunan $u \cdot v$ **bukan** $u' \cdot v'$. Aturan yang benar:

$$(uv)' = u'v + uv'$$

Contohnya, untuk $x^2(3x + 1)$ ambil $u = x^2$ dan $v = 3x + 1$:

$$2x(3x + 1) + x^2 \cdot 3 = 9x^2 + 2x$$

Kita bisa memeriksanya. Jika dikalikan dulu, fungsinya menjadi $3x^3 + x^2$, dan turunannya juga $9x^2 + 2x$.

## Aturan hasil bagi

$$\left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2}, \quad v \ne 0$$

Perhatikan urutannya, karena ada tanda kurang di pembilang. Untuk $\frac{x}{x+1}$:

$$\frac{1 \cdot (x+1) - x \cdot 1}{(x+1)^2} = \frac{1}{(x+1)^2}$$

## Aturan rantai

Aturan rantai dipakai ketika ada fungsi di dalam fungsi, misalnya $(3x+1)^5$. Turunkan bagian luarnya, lalu kalikan dengan turunan bagian dalamnya:

$$\big(f(g(x))\big)' = f'(g(x)) \cdot g'(x)$$

Di sini bagian luarnya "pangkat lima" dan bagian dalamnya $3x + 1$, sehingga

$$5(3x+1)^4 \cdot 3 = 15(3x+1)^4$$

Kesalahan yang paling umum adalah lupa mengalikan dengan turunan bagian dalam, yaitu angka $3$ pada contoh ini.

## Memilih aturan

Sebelum menghitung, lihat dulu bentuk fungsinya. Apakah berupa penjumlahan, perkalian, pembagian, atau fungsi di dalam fungsi? Kadang menyederhanakan fungsi lebih dulu membuat kamu cukup memakai aturan pangkat.

## Coba sendiri

Tentukan turunan fungsi berikut.

1. $f(x) = 5x^4 - 2x + 8$
2. $f(x) = (x^2 + 1)^3$
3. $f(x) = \frac{2x}{x + 3}$

## Kunci jawaban

1. $f'(x) = 20x^3 - 2$
2. $f'(x) = 6x(x^2 + 1)^2$
3. $f'(x) = \frac{6}{(x+3)^2}$
