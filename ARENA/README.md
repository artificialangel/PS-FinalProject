# Simulation Using ARENA 10.2

[Result Data File](./Data/)

## Model Description
> Kedua sistem telepon dimodelkan di Arena sebagai simulasi terminating. Pelanggan datang secara Poisson dengan interarrival eksponensial mean 1,0 menit. Zippytel dimodelkan sebagai satu server dengan waktu layanan eksponensial mean 0,9 menit. Klunkytel dimodelkan sebagai satu antrean dengan dua server paralel (resource berkapasitas 2), masing-masing dengan waktu layanan eksponensial mean 1,8 menit. Kedua sistem mulai dalam keadaan kosong dan idle, dan setiap replikasi berhenti setelah 100 pelanggan (Max Arrivals = 100). Tiap distribusi memakai stream bilangan acak yang berbeda, sehingga kedua sistem independen.

![Model](images\model.png)


## Parameter

| Komponen / Parameter | Detail / Spesifikasi |
| :--- | :--- |
| Proses Kedatangan | Distribusi Poisson ($\text{mean} = 1,0\text{ menit}$) |
| Sistem 1: Zippytel | $1\text{ server}$ ($\text{mean waktu layanan} = 0,9\text{ menit}$) |
| Sistem 2: Klunkytel | $2\text{ server}$, satu antrean ($\text{mean waktu layanan} = 1,8\text{ menit per server}$) |
| Kondisi Awal | Sistem mulai dalam keadaan kosong dan *idle* |
| Ukuran Kinerja | *Delay* antrean untuk $100\text{ pelanggan pertama}$ |

## Simulation Result

### Paired-t, n = 5
> Dengan lima replikasi independen tiap sistem, rata-rata delay antrean 100 pelanggan pertama adalah 3,576 menit untuk Zippytel dan 2,514 menit untuk Klunkytel. Selisih tiap replikasi (Zippytel dikurangi Klunkytel) memiliki rata-rata 1,063 menit dan simpangan baku 2,202 menit. Dengan t(0,95; 4) = 2,132, half-width selang kepercayaan 90% adalah 2,099 menit, sehingga selang untuk ζ adalah [-1,04; 3,16] menit. Selang ini memuat 0, sehingga dengan lima replikasi belum dapat disimpulkan sistem mana yang lebih baik.

A. **Resul Data Table**

Compiled Result are inside [Result Data File](./simulation-result/1/10.2-A_rpt.xlsm) on `Result` page

B. *Output Analysis*

![Output-Analyzer-1](images/oa-1.png)