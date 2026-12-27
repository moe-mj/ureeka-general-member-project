Gempa bermagnitudo 7 terdengar tidak jauh berbeda dari magnitudo 5. Hanya selisih dua. Padahal, guncangan yang tercatat pada jarak yang sama kira-kira **seratus kali** lebih besar.

Magnitudo memakai **skala logaritma**. Pada skala ini, setiap langkah bukan menambah, melainkan mengalikan.

## Mengapa diperlukan

Coba letakkan 1, 10, 100, dan 1000 pada garis bilangan biasa. Angka 1 dan 10 hampir berimpit. Pada skala logaritma, keempatnya berjarak sama:

![Pada garis biasa, 1 dan 10 berimpit di dekat nol. Pada skala logaritma, 1, 10, 100, dan 1000 berjarak sama, dan setiap langkah dikali 10.](/diagrams/dua-skala.svg)

Yang ditandai sebenarnya adalah logaritmanya: $0, 1, 2, 3$.

## Gempa bumi

Secara kasar, naik satu magnitudo berarti:

- amplitudo getaran yang tercatat dikali $10$
- energi yang dilepaskan dikali $10^{1{,}5} \approx 32$

Untuk selisih dua magnitudo, amplitudonya dikali $10^2 = 100$ dan energinya dikali $10^3 = 1000$.

## Tingkat keasaman

Derajat keasaman, atau **pH**, dihitung dari konsentrasi ion hidrogen dalam mol per liter:

$$\text{pH} = -\log [\text{H}^+]$$

Air murni pada suhu 25°C memiliki pH 7, artinya konsentrasinya $10^{-7}$. Larutan dengan pH 3 memiliki konsentrasi $10^{-3}$, yaitu

$$\frac{10^{-3}}{10^{-7}} = 10^4 = 10.000$$

kali lebih besar. Karena ada tanda negatif di rumusnya, pH yang lebih **rendah** berarti lebih **asam**.

## Kuat bunyi

Tingkat bunyi dalam **desibel** membandingkan intensitas $I$ dengan $I_0$, kira-kira bunyi terlemah yang bisa didengar manusia:

$$\beta = 10 \log \frac{I}{I_0}$$

Dari 60 dB ke 90 dB, selisihnya 30. Intensitasnya dikali $10^{30/10} = 1000$.

Dua mesin yang sama kuat tidak menghasilkan dua kali lipat desibel. Intensitasnya dikali 2, jadi tingkat bunyinya hanya bertambah $10 \log 2 \approx 3$ dB.

**Hati-hati:** nilai pada skala logaritma tidak bisa dijumlahkan atau dibandingkan langsung. Bunyi 80 dB bukan dua kali bunyi 40 dB. Intensitasnya $10^4$ kali lipat.

## Membaca grafik

Jika sumbu tegaknya memakai skala logaritma, pertumbuhan eksponen terlihat sebagai garis lurus:

![Data yang sama pada dua sumbu. Dengan sumbu biasa berupa kurva yang melonjak, dengan sumbu logaritma berupa garis lurus.](/diagrams/grafik-skala-log.svg)

Alasannya, dari $y = a \cdot b^x$ kita mendapat

$$\log y = \log a + x \log b$$

Ini persamaan garis dengan kemiringan $\log b$. Grafik seperti ini berguna untuk melihat apakah sesuatu tumbuh dengan persentase yang tetap. Selalu periksa angka di sumbunya: garis yang tampak landai bisa berarti pertumbuhan yang sangat cepat.

## Coba sendiri

1. Berapa kali lebih besar amplitudo gempa bermagnitudo 8 dibandingkan magnitudo 5, pada jarak yang sama?
2. Larutan A memiliki pH 2 dan larutan B memiliki pH 4. Berapa kali konsentrasi ion hidrogen A dibandingkan B?
3. Berapa kali intensitas bunyi 70 dB dibandingkan 50 dB?

## Kunci jawaban

1. $1000$ kali
2. $100$ kali
3. $100$ kali
