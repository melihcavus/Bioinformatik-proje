import numpy as np

# DNA harflerini sayılara çevirecek haritalama (Encoding) sözlüğü.
NUCLEOTIDE_MAP = {
    'A': [1.0, 0.0, 0.0, 0.0],
    'C': [0.0, 1.0, 0.0, 0.0],
    'G': [0.0, 0.0, 1.0, 0.0],
    'T': [0.0, 0.0, 0.0, 1.0],
    '-': [0.0, 0.0, 0.0, 0.0]  # Boşluk (gap) durumu
}

def sequence_to_signal(sequence):
    """
    Metin formatındaki bir DNA dizisini sayısal bir sinyale dönüştürür.
    """
    signal = []
    for char in sequence:
        vector = NUCLEOTIDE_MAP.get(char.upper(), [0.0, 0.0, 0.0, 0.0])
        signal.append(vector)
    return np.array(signal)

def get_best_shift(seq1, seq2):
    """
    İki DNA dizisi arasındaki en iyi kayma miktarını FFT ile hesaplar.
    """
    sig1 = sequence_to_signal(seq1)
    sig2 = sequence_to_signal(seq2)
    
    len1 = len(sig1)
    len2 = len(sig2)
    n = len1 + len2
    
    total_correlation = np.zeros(n)
    
    for i in range(4):
        s1 = sig1[:, i]
        s2 = sig2[:, i]
        
        fft_s1 = np.fft.fft(s1, n=n)
        fft_s2 = np.fft.fft(s2, n=n)
        
        cross_corr_freq = fft_s1 * np.conj(fft_s2)
        cross_corr_time = np.fft.ifft(cross_corr_freq)
        
        total_correlation += np.real(cross_corr_time)
        
    best_shift_index = np.argmax(total_correlation)
    
    if best_shift_index > len1:
        shift = best_shift_index - n
    else:
        shift = best_shift_index
        
    return shift

def align_two_sequences(seq1, seq2):
    """
    İki diziyi FFT'den gelen kayma miktarına (shift) göre boşluklar (-) 
    ekleyerek hizalar ve eşit uzunluğa getirir.
    """
    shift = get_best_shift(seq1, seq2)
    
    if shift >= 0:
        aligned_seq1 = seq1
        aligned_seq2 = ("-" * shift) + seq2
    else:
        aligned_seq1 = ("-" * abs(shift)) + seq1
        aligned_seq2 = seq2
        
    max_len = max(len(aligned_seq1), len(aligned_seq2))
    aligned_seq1 = aligned_seq1.ljust(max_len, '-')
    aligned_seq2 = aligned_seq2.ljust(max_len, '-')
    
    return aligned_seq1, aligned_seq2

def align_multiple_sequences(sequences_dict):
    """
    Sözlük (dict) olarak verilen ikiden fazla diziyi sırayla hizalar.
    Bunu yaparken basit bir 'Progresif Hizalama' yaklaşımı kullanır.
    """
    names = list(sequences_dict.keys())
    seqs = list(sequences_dict.values())
    
    if len(seqs) <= 1:
        return sequences_dict
        
    # İlk diziyi merkez (referans) olarak kabul ediyoruz
    aligned_results = {names[0]: seqs[0]}
    reference_seq = seqs[0]
    
    # Diğer tüm dizileri sırayla referans dizimizin üzerine ekliyoruz
    for i in range(1, len(seqs)):
        current_name = names[i]
        current_seq = seqs[i]
        
        # Mevcut diziyi, giderek büyüyen referans dizimizle hizala
        ref_aligned, cur_aligned = align_two_sequences(reference_seq, current_seq)
        
        # Yeni diziyi sonuçlara ekle
        aligned_results[current_name] = cur_aligned
        
        # Referans diziyi güncelle (yeni boşluklar eklenmiş olabilir)
        reference_seq = ref_aligned
        aligned_results[names[0]] = reference_seq
        
        # Daha önceden eklenmiş dizilerin uzunluklarını son duruma göre eşitle (Padding)
        max_len = len(reference_seq)
        for name in aligned_results:
            if name != current_name:
                aligned_results[name] = aligned_results[name].ljust(max_len, '-')
                
    return aligned_results