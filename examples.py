"""
HIZLI ÖRNEK VE DENEMELER
========================

Bu dosya çeşitli kullanım senaryolarını gösterir.
"""

from random_number_generator import (
    LinearCongruentialGenerator,
    MersenneTwisterCustom,
    StatisticalAnalyzer
)


def example_1_basic_usage():
    """Örnek 1: Temel Kullanım"""
    print("\n" + "="*70)
    print("ÖRNEK 1: TEMEL KULLANIM")
    print("="*70)
    
    # LCG oluştur ve 10 sayı üret
    lcg = LinearCongruentialGenerator(seed=42)
    numbers = lcg.generate(10)
    
    print("\nLinear Congruential Generator - İlk 10 Rastgele Sayı:")
    for i, num in enumerate(numbers, 1):
        print(f"  {i:2d}. {num:.6f}")


def example_2_bits_generation():
    """Örnek 2: Bit Dizisi Üretme"""
    print("\n" + "="*70)
    print("ÖRNEK 2: BIT DİZİSİ ÜRETME")
    print("="*70)
    
    # Mersenne Twister ile bitler üret
    mt = MersenneTwisterCustom(seed=42)
    bits = mt.generate_bits(50)
    
    print("\nMersenne Twister - İlk 50 Bit:")
    print("".join(str(b) for b in bits))
    
    # Bloklara böl
    print("\nBloklara Ayrılmış (her 10 bit):")
    for i in range(0, len(bits), 10):
        block = "".join(str(b) for b in bits[i:i+10])
        print(f"  {block}")


def example_3_comparison():
    """Örnek 3: Algoritmaları Karşılaştırma"""
    print("\n" + "="*70)
    print("ÖRNEK 3: KARŞILAŞTIRMA")
    print("="*70)
    
    seed = 12345
    count = 1000
    
    # LCG
    lcg = LinearCongruentialGenerator(seed)
    lcg_bits = lcg.generate_bits(count)
    lcg_analyzer = StatisticalAnalyzer(lcg_bits)
    
    # Mersenne Twister
    mt = MersenneTwisterCustom(seed)
    mt_bits = mt.generate_bits(count)
    mt_analyzer = StatisticalAnalyzer(mt_bits)
    
    # Sonuçlar
    print(f"\nÜretilen Bit Sayısı: {count}\n")
    
    print("LCG:")
    lcg_dist = lcg_analyzer.count_distribution()
    print(f"  0'lar: {lcg_dist['0']} ({100*lcg_dist['0']/count:.2f}%)")
    print(f"  1'ler: {lcg_dist['1']} ({100*lcg_dist['1']/count:.2f}%)")
    print(f"  Entropy: {lcg_analyzer.entropy():.6f}")
    
    print("\nMersenne Twister:")
    mt_dist = mt_analyzer.count_distribution()
    print(f"  0'lar: {mt_dist['0']} ({100*mt_dist['0']/count:.2f}%)")
    print(f"  1'ler: {mt_dist['1']} ({100*mt_dist['1']/count:.2f}%)")
    print(f"  Entropy: {mt_analyzer.entropy():.6f}")


def example_4_statistical_tests():
    """Örnek 4: İstatistiksel Testler"""
    print("\n" + "="*70)
    print("ÖRNEK 4: İSTATİSTİKSEL TESTLER")
    print("="*70)
    
    # 10000 bit üret
    mt = MersenneTwisterCustom(seed=999)
    bits = mt.generate_bits(10000)
    analyzer = StatisticalAnalyzer(bits)
    
    print(f"\nKaynaklandırılan Bit Sayısı: 10,000\n")
    
    # Chi-Square
    chi_sq, obs_0, obs_1 = analyzer.chi_square_test()
    print(f"✓ CHI-SQUARE TESTİ")
    print(f"  χ² = {chi_sq:.6f}")
    print(f"  Kritik Değer = 3.841")
    print(f"  Sonuç: {'GEÇTI ✓' if chi_sq < 3.841 else 'BAŞARISIZ ✗'}")
    
    # Entropy
    entropy = analyzer.entropy()
    print(f"\n✓ SHANNON ENTROPİ")
    print(f"  H = {entropy:.6f}")
    print(f"  İdeal = 1.000000")
    print(f"  Fark = {1 - entropy:.6f}")
    
    # Runs Test
    runs, exp_runs = analyzer.runs_test()
    print(f"\n✓ RUNS TESTİ")
    print(f"  Gözlenen = {runs}")
    print(f"  Beklenen = {exp_runs:.2f}")
    print(f"  Fark = {abs(runs - exp_runs):.2f}")
    
    # Oto-Korelasyon
    autocorr = analyzer.autocorrelation()
    print(f"\n✓ OTO-KORELASYON")
    print(f"  r = {autocorr:.6f}")
    print(f"  İdeal ≈ 0.000000")


def example_5_seed_importance():
    """Örnek 5: Seed'in Önemi"""
    print("\n" + "="*70)
    print("ÖRNEK 5: SEED'İN ÖNEMİ")
    print("="*70)
    
    print("\nAynı Seed - Aynı Sonuçlar:")
    
    lcg1 = LinearCongruentialGenerator(seed=42)
    result1 = lcg1.generate_bits(20)
    
    lcg2 = LinearCongruentialGenerator(seed=42)
    result2 = lcg2.generate_bits(20)
    
    result1_str = "".join(str(b) for b in result1)
    result2_str = "".join(str(b) for b in result2)
    
    print(f"  LCG1: {result1_str}")
    print(f"  LCG2: {result2_str}")
    print(f"  Eşit mi? {result1_str == result2_str} ✓")
    
    print("\nFarklı Seed - Farklı Sonuçlar:")
    
    lcg3 = LinearCongruentialGenerator(seed=123)
    result3 = lcg3.generate_bits(20)
    result3_str = "".join(str(b) for b in result3)
    
    print(f"  LCG1: {result1_str}")
    print(f"  LCG3: {result3_str}")
    print(f"  Eşit mi? {result1_str == result3_str}")


def example_6_period_demonstration():
    """Örnek 6: Periyot Gösterimi"""
    print("\n" + "="*70)
    print("ÖRNEK 6: PERİYOT GÖSTERİMİ")
    print("="*70)
    
    print("\nLCG Periyodu (LCG küçük m ile örnek):")
    print("  m = 16 kullanarak:")
    
    # Küçük m ile LCG
    class SmallLCG:
        def __init__(self, seed, a=5, c=1, m=16):
            self.a, self.c, self.m = a, c, m
            self.current = seed
        
        def next(self):
            self.current = (self.a * self.current + self.c) % self.m
            return self.current
    
    lcg_small = SmallLCG(seed=1)
    sequence = [lcg_small.next() for _ in range(20)]
    
    print(f"  Sıra: {sequence}")
    print(f"  Tekrar edilen değer bulundu: {len(sequence) != len(set(sequence))}")
    
    # Normal LCG
    print("\nNormal LCG Periyodu (m = 2^32):")
    print("  Pratik olarak sonsuz sayı üretebilir")
    print("  Periyot ≈ 4.3 milyar")


def example_7_practical_application():
    """Örnek 7: Pratik Uygulamalar"""
    print("\n" + "="*70)
    print("ÖRNEK 7: PRATİK UYGULAMALAR")
    print("="*70)
    
    # Zar Simulasyonu
    print("\n📊 ZAR SİMÜLASYONU (100 atış):")
    mt = MersenneTwisterCustom(seed=42)
    
    rolls = []
    for _ in range(100):
        roll = int(mt.generate(1)[0] * 6) + 1
        rolls.append(roll)
    
    # Histogram
    from collections import Counter
    counts = Counter(rolls)
    
    for face in range(1, 7):
        count = counts[face]
        bar = "█" * (count // 2)
        print(f"  {face}: {bar} ({count})")
    
    # Madeni Para Simulasyonu
    print("\n🪙 MADENİ PARA SİMÜLASYONU (100 atış):")
    lcg = LinearCongruentialGenerator(seed=42)
    flips = lcg.generate_bits(100)
    
    heads = sum(flips)
    tails = 100 - heads
    
    print(f"  Yazı: {'█' * (heads // 3)} ({heads})")
    print(f"  Tura: {'█' * (tails // 3)} ({tails})")


def example_8_monte_carlo():
    """Örnek 8: Monte Carlo Yöntemi"""
    print("\n" + "="*70)
    print("ÖRNEK 8: MONTE CARLO YÖNTEMİ - Pi Tahmini")
    print("="*70)
    
    print("\nDaire ve Kare Yöntemi (10,000 nokta):\n")
    
    mt = MersenneTwisterCustom(seed=42)
    
    # Rastgele noktalar üret
    samples = 10000
    points_in_circle = 0
    
    for _ in range(samples):
        x = mt.generate(1)[0]
        y = mt.generate(1)[0]
        
        # Birim dairenin içinde mi?
        if (x*x + y*y) <= 1:
            points_in_circle += 1
    
    # π tahmini
    pi_estimate = 4 * points_in_circle / samples
    actual_pi = 3.14159265359
    error = abs(pi_estimate - actual_pi)
    
    print(f"  Örnekleme Sayısı: {samples}")
    print(f"  Daire İçindeki Noktalar: {points_in_circle}")
    print(f"  π Tahmini: {pi_estimate:.6f}")
    print(f"  Gerçek π: {actual_pi:.6f}")
    print(f"  Hata: {error:.6f} ({error/actual_pi*100:.2f}%)")


if __name__ == "__main__":
    print("\n" + "█"*70)
    print("RASTGELE SAYI ÜRETECI - ÖRNEK VE DENEMELER")
    print("█"*70)
    
    # Örnekleri çalıştır
    example_1_basic_usage()
    example_2_bits_generation()
    example_3_comparison()
    example_4_statistical_tests()
    example_5_seed_importance()
    example_6_period_demonstration()
    example_7_practical_application()
    example_8_monte_carlo()
    
    print("\n" + "█"*70)
    print("✓ TÜM ÖRNEKLER TAMAMLANDI")
    print("█"*70 + "\n")
