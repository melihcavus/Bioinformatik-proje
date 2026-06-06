import os

def read_fasta(file_path):
    """
    Verilen dosya yolundaki FASTA formatlı genetik dizileri okur.
    
    Parametre:
        file_path (str): Okunacak dosyanın yolu.
        
    Dönüş:
        dict: Anahtarları dizi isimleri, değerleri DNA/RNA harfleri olan sözlük.
              Örn: {'Dizi_1': 'ATGCGT...', 'Dizi_2': 'ATCG...'}
    """
    sequences = {}
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Belirtilen dosya bulunamadı: {file_path}")
        
    with open(file_path, 'r', encoding='utf-8') as file:
        current_name = ""
        current_seq = []
        
        for line in file:
            line = line.strip()
            
            # Boş satırları atla
            if not line:
                continue
                
            if line.startswith(">"):
                # Önceki diziyi tamamla ve sözlüğe ekle
                if current_name:
                    # String birleştirme işlemi için list join kullanmak daha performanslıdır
                    sequences[current_name] = "".join(current_seq)
                
                # Yeni dizi ismini kaydet (başındaki '>' işaretini atarak)
                current_name = line[1:]
                current_seq = []
            else:
                # DNA harflerini listeye ekle (Hata payını azaltmak için hepsini büyük harf yapıyoruz)
                current_seq.append(line.upper())
                
        # Dosya bittiğinde son kalan diziyi de sözlüğe ekle
        if current_name:
            sequences[current_name] = "".join(current_seq)
            
    return sequences