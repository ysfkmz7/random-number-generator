"""
RASTGELE SAYI ÜRETECI ALGORITMASI
=====================================

Bu modül, istatistiksel kalitesi yüksek rastgele sayılar üretmek için
Linear Congruential Generator (LCG) algoritmasını ve Mersenne Twister
algoritmasını kullanır.

KURALLAR:
1. Rastgele olmalı: Herhangi bir pattern olmamalı
2. İstatistiksel kalite: 0'ların sayısı 1'lerin sayısına eşit olmalı

Yazar: Rastgele Sayı Üreteci Projesi
Tarih: 2026
"""

import numpy as np
from typing import List, Tuple, Dict
import matplotlib.pyplot as plt
from collections import Counter


class LinearCongruentialGenerator:
    """
    LINEAR CONGRUENTIAL GENERATOR (LCG) - DOĞRUSAL UYUM GENERATÖRÜü
    
    ============================================================================
    PSEUDOKOD:
    ============================================================================
    
    FUNCTION linear_congruential_generator(seed, a, c, m, n):
        INPUT:
            seed: Başlangıç değeri (tohum/seed)
            a: Çarpan (multiplicand) - tipik değer: 1664525
            c: Increment (artış) - tipik değer: 1013904223
            m: Modulus (modulo) - tipik değer: 2^32
            n: Kaç adet random sayı üretileceği
        
        OUTPUT:
            random_numbers: n adet random sayı listesi (0 ile 1 arasında)
        
        BEGIN
            current_value = seed
            random_numbers = boş liste
            
            FOR i = 1 TO n DO
                // Temel LCG formülü: X(n+1) = (a*X(n) + c) mod m
                current_value = (a * current_value + c) MOD m
                
                // Normalized değere çevir (0 ile 1 arasında)
                random_number = current_value / m
                
                // Listeye ekle
                random_numbers.append(random_number)
            END FOR
            
            RETURN random_numbers
        END
    
    ============================================================================
    ALGORİTMA AÇIKLAMASI:
    ============================================================================
    
    LCG, en basit ve en eski psödorandom sayı üreticidir.
    
    Matematiksel Formül:
    X(n+1) = (a × X(n) + c) mod m
    
    Parametreler:
    • X(n): n. adımdaki değer
    • a (Çarpan): Daha iyi dağılım sağlayan değer (1664525)
    • c (Artış): Periyodu uzatan değer (1013904223)
    • m (Modulus): Üretilen sayıların maksimum değeri (2^32 = 4,294,967,296)
    
    Avantajları:
    ✓ Çok hızlı çalışır
    ✓ Hafif bellek kullanır
    ✓ Basit algoritma
    
    Dezavantajları:
    ✗ Daha düşük kaliteli randomness
    ✗ Düşük boyutlarda kalıplara sahip olabilir
    
    ============================================================================
    """
    
    def __init__(self, seed: int = 12345):
        """
        LCG'yi başlatır.
        
        Args:
            seed (int): Başlangıç değeri
        """
        # Parametreler (MINSTD standartı)
        self.a = 1664525          # Çarpan
        self.c = 1013904223       # Artış
        self.m = 2**32            # Modulus (2^32)
        self.seed = seed
        self.current = seed
        
    def generate(self, count: int) -> List[float]:
        """
        LCG kullanarak rastgele sayılar üretir.
        
        Args:
            count (int): Kaç adet sayı üretilecek
            
        Returns:
            List[float]: 0 ile 1 arasında rastgele sayılar
        """
        numbers = []
        
        for _ in range(count):
            # LCG Formülü: X(n+1) = (a*X(n) + c) mod m
            self.current = (self.a * self.current + self.c) % self.m
            
            # Normalizasyon: [0, 1] aralığına dönüştür
            normalized = self.current / self.m
            numbers.append(normalized)
        
        return numbers
    
    def generate_bits(self, count: int) -> List[int]:
        """
        Rastgele bit dizisi üretir (0 veya 1).
        
        Args:
            count (int): Kaç adet bit üretilecek
            
        Returns:
            List[int]: 0 veya 1 değerlerinden oluşan liste
        """
        numbers = self.generate(count)
        # 0.5'ten büyükse 1, küçükse 0
        bits = [1 if num >= 0.5 else 0 for num in numbers]
        return bits


class MersenneTwisterCustom:
    """
    MERSENNE TWISTER ALGORİTMASI
    
    ============================================================================
    PSEUDOKOD:
    ============================================================================
    
    FUNCTION mersenne_twister_generate(seed, n):
        INPUT:
            seed: Başlangıç değeri
            n: Üretilecek sayı adedi
        
        OUTPUT:
            random_numbers: Üretilen rastgele sayılar
        
        BEGIN
            // MT19937 parametreleri
            N = 624
            M = 397
            MATRIX_A = 0x9908b0df
            UPPER_MASK = 0x80000000
            LOWER_MASK = 0x7fffffff
            
            // State vektörü başlat
            mt = dizi[N]
            mt[0] = seed
            
            FOR i = 1 TO N-1 DO
                mt[i] = (1812433253 * (mt[i-1] XOR (mt[i-1] >> 30)) + i) & 0xffffffff
            END FOR
            
            mti = N
            random_numbers = boş liste
            
            FOR j = 1 TO n DO
                IF mti >= N THEN
                    twist_operation(mt)
                    mti = 0
                END IF
                
                y = mt[mti]
                y = y XOR (y >> 11)
                y = y XOR ((y << 7) AND 0x9d2c5680)
                y = y XOR ((y << 15) AND 0xefc60000)
                y = y XOR (y >> 18)
                
                random_numbers.append(y / 2^32)
                mti = mti + 1
            END FOR
            
            RETURN random_numbers
        END
    
    ============================================================================
    ALGORİTMA AÇIKLAMASI:
    ============================================================================
    
    Mersenne Twister, modern ve yüksek kaliteli bir PRNG algoritmasıdır.
    Adı matematiksel bir formülde kullanılan Mersenne asallarından gelir.
    
    Özellikler:
    • Devasa periyot: 2^19937 - 1 (pratik olarak sonsuz)
    • 623 boyutlu eşit dağılım
    • Yüksek hızlı üretim
    • İstatistiksel testleri geçer
    
    Avantajları:
    ✓ Çok yüksek kaliteli randomness
    ✓ Çok uzun periyot
    ✓ Hızlı ve verimli
    ✓ İstatistiksel testleri geçer
    
    Dezavantajları:
    ✗ LCG'den daha fazla bellek kullanır
    ✗ Biraz daha yavaş (yine de çok hızlı)
    
    ============================================================================
    """
    
    def __init__(self, seed: int = 12345):
        """Mersenne Twister'ı başlatır."""
        self.N = 624
        self.M = 397
        self.MATRIX_A = 0x9908b0df
        self.UPPER_MASK = 0x80000000
        self.LOWER_MASK = 0x7fffffff
        
        self.mt = [0] * self.N
        self.mti = self.N + 1
        
        self.init_genrand(seed)
    
    def init_genrand(self, s: int):
        """Seed ile başlat."""
        self.mt[0] = s & 0xffffffff
        for i in range(1, self.N):
            self.mt[i] = (1812433253 * (self.mt[i-1] ^ (self.mt[i-1] >> 30)) + i) & 0xffffffff
        self.mti = self.N
    
    def genrand_int32(self) -> int:
        """32-bit integer üret."""
        if self.mti >= self.N:
            self._twist()
        
        y = self.mt[self.mti]
        self.mti += 1
        
        # Tempering
        y ^= (y >> 11)
        y ^= (y << 7) & 0x9d2c5680
        y ^= (y << 15) & 0xefc60000
        y ^= (y >> 18)
        
        return y & 0xffffffff
    
    def _twist(self):
        """Twist işlemi gerçekleştir."""
        for i in range(self.N - self.M):
            y = (self.mt[i] & self.UPPER_MASK) | (self.mt[i+1] & self.LOWER_MASK)
            self.mt[i] = self.mt[i+self.M] ^ (y >> 1) ^ ((0 - (y & 1)) & self.MATRIX_A)
        
        for i in range(self.N - self.M, self.N - 1):
            y = (self.mt[i] & self.UPPER_MASK) | (self.mt[i+1] & self.LOWER_MASK)
            self.mt[i] = self.mt[i-(self.N-self.M)] ^ (y >> 1) ^ ((0 - (y & 1)) & self.MATRIX_A)
        
        y = (self.mt[self.N-1] & self.UPPER_MASK) | (self.mt[0] & self.LOWER_MASK)
        self.mt[self.N-1] = self.mt[self.M-1] ^ (y >> 1) ^ ((0 - (y & 1)) & self.MATRIX_A)
        self.mti = 0
    
    def generate(self, count: int) -> List[float]:
        """Rastgele sayılar üret."""
        numbers = []
        for _ in range(count):
            numbers.append(self.genrand_int32() / (2**32))
        return numbers
    
    def generate_bits(self, count: int) -> List[int]:
        """Rastgele bit dizisi üret."""
        numbers = self.generate(count)
        bits = [1 if num >= 0.5 else 0 for num in numbers]
        return bits


class StatisticalAnalyzer:
    """
    İSTATİSTİKSEL ANALİZ SINIFI
    
    Rastgele sayı üreteçlerinin kalitesini analiz eder.
    """
    
    def __init__(self, data: List[int]):
        """
        Analiz için veri al.
        
        Args:
            data: Bit dizisi (0 ve 1'lerden oluşan liste)
        """
        self.data = data
        self.n = len(data)
    
    def count_distribution(self) -> Dict[str, int]:
        """0 ve 1 sayılarını say."""
        counter = Counter(self.data)
        return {
            '0': counter.get(0, 0),
            '1': counter.get(1, 0),
            'Toplam': self.n
        }
    
    def chi_square_test(self) -> Tuple[float, float]:
        """
        Chi-Square testi: Dağılımın uniform olup olmadığını kontrol eder.
        
        PSEUDOKOD:
        χ² = Σ((Gözlenen - Beklenen)² / Beklenen)
        
        Returns:
            Tuple: (χ² değeri, p-değeri)
        """
        expected = self.n / 2  # İdeal durumda n/2 adet 0 ve n/2 adet 1
        observed_0 = self.data.count(0)
        observed_1 = self.data.count(1)
        
        chi_square = ((observed_0 - expected)**2 / expected) + \
                     ((observed_1 - expected)**2 / expected)
        
        # p-değeri yaklaşık hesaplama (chi2 dağılımından)
        return chi_square, observed_0, observed_1
    
    def runs_test(self) -> Tuple[int, float]:
        """
        Runs testi: Veride kaç adet "run" (aynı değerin ardışık tekrarı) var.
        
        Başarısız örnek: 0000 1111 0000 1111 (Çok az run = kötü randomness)
        Başarılı örnek: 0101 0101 0101 0101 (Çok fazla run)
        
        Returns:
            Tuple: (Run sayısı, Beklenen run sayısı)
        """
        runs = 1
        for i in range(1, len(self.data)):
            if self.data[i] != self.data[i-1]:
                runs += 1
        
        # Beklenen run sayısı
        n0 = self.data.count(0)
        n1 = self.data.count(1)
        expected_runs = (2 * n0 * n1) / (n0 + n1) + 1
        
        return runs, expected_runs
    
    def entropy(self) -> float:
        """
        Shannon Entropi: Rastgelelik miktarını ölçer.
        
        FORMÜL:
        H = -Σ(p_i * log2(p_i))
        
        Mükemmel durumda: H = 1 (maksimum entropy)
        Kötü durumda: H = 0 (hiç rastgelelik yok)
        
        Returns:
            float: Entropy değeri (0 ile 1 arasında)
        """
        counter = Counter(self.data)
        entropy = 0.0
        
        for count in counter.values():
            if count > 0:
                p = count / self.n
                entropy -= p * np.log2(p)
        
        return entropy
    
    def autocorrelation(self, lag: int = 1) -> float:
        """
        Oto-korelasyon: Verinin kendisiyle korelasyonu.
        
        Düşük oto-korelasyon = İyi randomness
        Yüksek oto-korelasyon = Kötü randomness
        
        Args:
            lag: Kaç adım kaydırma
            
        Returns:
            float: Oto-korelasyon değeri
        """
        mean = np.mean(self.data)
        c0 = np.sum((np.array(self.data) - mean) ** 2) / self.n
        c_lag = np.sum((np.array(self.data[:-lag]) - mean) * 
                       (np.array(self.data[lag:]) - mean)) / self.n
        
        if c0 == 0:
            return 0
        return c_lag / c0
    
    def print_report(self):
        """Detaylı analiz raporu yazdır."""
        print("\n" + "="*70)
        print("İSTATİSTİKSEL ANALİZ RAPORU")
        print("="*70)
        
        # 1. Dağılım analizi
        dist = self.count_distribution()
        print("\n1. DAĞILIM ANALİZİ")
        print(f"   0'ların sayısı: {dist['0']} ({100*dist['0']/dist['Toplam']:.2f}%)")
        print(f"   1'lerin sayısı: {dist['1']} ({100*dist['1']/dist['Toplam']:.2f}%)")
        print(f"   Toplam: {dist['Toplam']}")
        
        # 2. Chi-Square testi
        chi_sq, obs_0, obs_1 = self.chi_square_test()
        print(f"\n2. CHI-SQUARE TESTİ")
        print(f"   χ² değeri: {chi_sq:.6f}")
        print(f"   Yorumu: {'✓ Uniform dağılım' if chi_sq < 3.841 else '✗ Uniform değil'}")
        
        # 3. Runs testi
        runs, exp_runs = self.runs_test()
        print(f"\n3. RUNS TESTİ (Ardışık değişim)")
        print(f"   Gözlenen run sayısı: {runs}")
        print(f"   Beklenen run sayısı: {exp_runs:.2f}")
        print(f"   Fark: {abs(runs - exp_runs):.2f}")
        
        # 4. Entropy
        ent = self.entropy()
        print(f"\n4. SHANNON ENTROPİ (Rastgelelik ölçüsü)")
        print(f"   Entropy değeri: {ent:.6f}")
        print(f"   Mükemmel değer: 1.000000")
        print(f"   Kalite: {'Çok iyi ✓' if ent > 0.99 else 'İyi' if ent > 0.95 else 'Orta' if ent > 0.90 else 'Kötü'}")
        
        # 5. Oto-korelasyon
        autocorr = self.autocorrelation()
        print(f"\n5. OTO-KORELASYON (lag=1)")
        print(f"   Oto-korelasyon değeri: {autocorr:.6f}")
        print(f"   Yorumu: {'Çok düşük (iyi) ✓' if abs(autocorr) < 0.05 else 'Düşük (iyi)' if abs(autocorr) < 0.10 else 'Yüksek (kötü)'}")
        
        print("\n" + "="*70)


def compare_generators(seed: int = 42, count: int = 10000):
    """
    İki algoritma karşılaştırması yapar.
    
    Args:
        seed: Başlangıç değeri
        count: Üretilecek sayı adedi
    """
    print("\n" + "█"*70)
    print("RASTGELE SAYI ÜRETİCİ KARŞILAŞTIRMASI")
    print("█"*70)
    
    # LCG
    print("\n[1/2] LCG Üretiliyor...")
    lcg = LinearCongruentialGenerator(seed)
    lcg_bits = lcg.generate_bits(count)
    lcg_analyzer = StatisticalAnalyzer(lcg_bits)
    
    # Mersenne Twister
    print("[2/2] Mersenne Twister Üretiliyor...")
    mt = MersenneTwisterCustom(seed)
    mt_bits = mt.generate_bits(count)
    mt_analyzer = StatisticalAnalyzer(mt_bits)
    
    # Sonuçlar
    print("\n╔" + "="*68 + "╗")
    print("║ LINEAR CONGRUENTIAL GENERATOR (LCG)                                ║")
    print("╚" + "="*68 + "╝")
    lcg_analyzer.print_report()
    
    print("\n╔" + "="*68 + "╗")
    print("║ MERSENNE TWISTER                                                   ║")
    print("╚" + "="*68 + "╝")
    mt_analyzer.print_report()
    
    return lcg_bits, mt_bits, lcg_analyzer, mt_analyzer


if __name__ == "__main__":
    # Temel kullanım örneği
    lcg_bits, mt_bits, lcg_analyzer, mt_analyzer = compare_generators(seed=12345, count=10000)
