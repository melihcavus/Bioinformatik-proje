# MelihMSA (Multiple Sequence Alignment)

MelihMSA, biyoinformatik analizleri için geliştirilmiş, MAFFT algoritması tabanlı (Hızlı Fourier Dönüşümü - FFT kullanan) bir Çoklu Dizi Hizalaması kütüphanesidir.

## Kurulum
Kütüphaneyi PyPI üzerinden kolayca kurabilirsiniz:
```bash
pip install MelihMSA

#Kullanım Örneği
from MelihMSA.utils import read_fasta
from MelihMSA.fft_alignment import align_multiple_sequences

# 1. FASTA dosyasını oku
diziler = read_fasta("ornek_veri.fasta")

# 2. Dizileri FFT algoritması ile hizala
hizalanmis_diziler = align_multiple_sequences(diziler)

# 3. Sonuçları görüntüle
for isim, dizi in hizalanmis_diziler.items():
    print(f"{isim}: {dizi}")
    