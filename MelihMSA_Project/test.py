from MelihMSA.utils import read_fasta
from MelihMSA.fft_alignment import align_multiple_sequences

try:
    diziler = read_fasta("ornek_veri.fasta")
    print("Veriler başarıyla okundu...\n")
    
    # 3. Aşama: Artık tüm dizileri aynı anda fonksiyonumuza yolluyoruz
    coklu_hizalama_sonucu = align_multiple_sequences(diziler)
    
    print("--- ÇOKLU HİZALAMA (MSA) SONUCU ---")
    for isim, dizi in coklu_hizalama_sonucu.items():
        print(f"{isim}: {dizi}")

except Exception as e:
    print(f"Bir hata oluştu: {e}")