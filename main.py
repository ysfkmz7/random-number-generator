"""
RASTGELE SAYI ÜRETİCİ - ANA PROGRAM
===================================

Bu program iki farklı rastgele sayı üretme algoritmasını karşılaştırır
ve detaylı analiz sunar.

Kullanım:
    python main.py
"""

import os
import sys
from random_number_generator import (
    LinearCongruentialGenerator,
    MersenneTwisterCustom,
    StatisticalAnalyzer,
    compare_generators
)
from visualization_analysis import (
    create_comprehensive_visualization,
    create_frequency_distribution,
    create_sequence_comparison,
    create_statistical_comparison_chart
)


def print_banner():
    """Program başlığını yazdır."""
    banner = """
╔════════════════════════════════════════════════════════════════════════╗
║                                                                        ║
║         RASTGELE SAYI ÜRETECI ANALİZ VE KARŞILAŞTIRMA SİSTEMİ          ║
║                                                                        ║
║  İçerir:                                                              ║
║    • Linear Congruential Generator (LCG)                             ║
║    • Mersenne Twister Algorithm                                      ║
║    • İstatistiksel Kalite Analizi                                    ║
║    • Detaylı Görselleştirmeler                                       ║
║                                                                        ║
╚════════════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def main():
    """Ana program akışı."""
    print_banner()
    
    # Parametreler
    SEED = 12345
    BIT_COUNT = 10000
    
    print(f"\n📋 Program Parametreleri:")
    print(f"   • Başlangıç Değeri (Seed): {SEED}")
    print(f"   • Üretilecek Bit Sayısı: {BIT_COUNT}")
    print(f"   • Çalışma Dizini: {os.getcwd()}")
    
    # AŞAMA 1: VERİ OLUŞTURMA
    print("\n" + "="*70)
    print("AŞAMA 1: RASTGELE SAYI ÜRETME")
    print("="*70)
    
    lcg_bits, mt_bits, lcg_analyzer, mt_analyzer = compare_generators(
        seed=SEED, 
        count=BIT_COUNT
    )
    
    # AŞAMA 2: DETAYLI ANALIZ
    print("\n" + "="*70)
    print("AŞAMA 2: DETAYLI GRAFİK VE ANALİZ")
    print("="*70)
    
    try:
        print("\n[1/4] Kapsamlı analiz grafiği oluşturuluyor...")
        create_comprehensive_visualization(lcg_bits, mt_bits, lcg_analyzer, mt_analyzer)
        
        print("[2/4] Frekans dağılımı grafiği oluşturuluyor...")
        create_frequency_distribution()
        
        print("[3/4] Sekans karşılaştırması grafiği oluşturuluyor...")
        create_sequence_comparison()
        
        print("[4/4] İstatistiksel karşılaştırma tablosu oluşturuluyor...")
        create_statistical_comparison_chart()
        
        print("\n✓ Tüm grafikler başarıyla oluşturuldu!")
        
    except ImportError as e:
        print(f"\n⚠️ Uyarı: {e}")
        print("Grafikleri oluşturmak için matplotlib ve seaborn gereklidir.")
        print("Yüklemek için: pip install matplotlib seaborn")
    
    # AŞAMA 3: ÖZET RAPOR
    print("\n" + "="*70)
    print("AŞAMA 3: ÖZET RAPOR")
    print("="*70)
    
    print("\n╔════════════════════════════════════════════════════════════╗")
    print("║              OLUŞTURULAN DOSYALAR                          ║")
    print("╚════════════════════════════════════════════════════════════╝\n")
    
    files = [
        ("random_number_generator.py", "Ana algoritma ve analiz sınıfları"),
        ("visualization_analysis.py", "Görselleştirme ve grafik oluşturma"),
        ("main.py", "Ana program dosyası"),
        ("README.md", "Detaylı dokumentasyon"),
        ("rastgele_sayi_analiz.png", "Kapsamlı analiz grafiği"),
        ("frekans_dagilimi.png", "Frekans dağılımı grafiği"),
        ("sekans_karsilastirmasi.png", "Sekans karşılaştırması grafiği"),
        ("istatistiksel_karsilastirma.png", "İstatistiksel karşılaştırma tablosu"),
    ]
    
    for filename, description in files:
        exists = "✓" if os.path.exists(filename) else "✗"
        print(f"  {exists} {filename:<35} - {description}")
    
    # AŞAMA 4: KALİTE ÖZETİ
    print("\n╔════════════════════════════════════════════════════════════╗")
    print("║              KALİTE ÖZET TABLOSU                          ║")
    print("╚════════════════════════════════════════════════════════════╝\n")
    
    print(f"{'Metrik':<30} {'LCG':<15} {'Mersenne Twister':<15}")
    print("─" * 60)
    
    # Dağılım
    lcg_dist = lcg_analyzer.count_distribution()
    mt_dist = mt_analyzer.count_distribution()
    lcg_balance = 100 - abs((lcg_dist['0'] - lcg_dist['1']) / lcg_dist['Toplam'] * 100)
    mt_balance = 100 - abs((mt_dist['0'] - mt_dist['1']) / mt_dist['Toplam'] * 100)
    
    print(f"{'Dağılım Dengesi %':<30} {lcg_balance:<15.2f} {mt_balance:<15.2f}")
    
    # Chi-Square
    lcg_chi, _, _ = lcg_analyzer.chi_square_test()
    mt_chi, _, _ = mt_analyzer.chi_square_test()
    print(f"{'Chi-Square Testi':<30} {lcg_chi:<15.6f} {mt_chi:<15.6f}")
    
    # Entropy
    lcg_ent = lcg_analyzer.entropy()
    mt_ent = mt_analyzer.entropy()
    print(f"{'Shannon Entropy':<30} {lcg_ent:<15.6f} {mt_ent:<15.6f}")
    
    # Oto-korelasyon
    lcg_ac = lcg_analyzer.autocorrelation()
    mt_ac = mt_analyzer.autocorrelation()
    print(f"{'Oto-Korelasyon':<30} {lcg_ac:<15.6f} {mt_ac:<15.6f}")
    
    # Runs Test
    lcg_runs, lcg_exp = lcg_analyzer.runs_test()
    mt_runs, mt_exp = mt_analyzer.runs_test()
    lcg_run_score = 1 - abs((lcg_runs - lcg_exp) / lcg_exp)
    mt_run_score = 1 - abs((mt_runs - mt_exp) / mt_exp)
    
    print(f"{'Runs Test Puanı':<30} {lcg_run_score:<15.6f} {mt_run_score:<15.6f}")
    
    # SONUÇ
    print("\n╔════════════════════════════════════════════════════════════╗")
    print("║                        SONUÇ                              ║")
    print("╚════════════════════════════════════════════════════════════╝\n")
    
    print("✓ LINEAR CONGRUENTIAL GENERATOR (LCG):")
    print("  • Basit ve hızlı algoritma")
    print("  • Düşük bellek kullanımı")
    print("  • Temel uygulamalar için uygun")
    print("  • Düşük kaliteli istatistiksel özellikler")
    
    print("\n✓ MERSENNE TWISTER:")
    print("  • Yüksek kaliteli rastgelelik")
    print("  • Mükemmel istatistiksel özellikler")
    print("  • Çok uzun periyot (2^19937 - 1)")
    print("  • Kriptografi dışı uygulamalar için ideal")
    
    print("\n" + "="*70)
    print("✓ PROGRAM BAŞARIYLA TAMAMLANDI!")
    print("="*70)
    
    print("\n💡 İpuçları:")
    print("  • Grafikleri görmek için: rastgele_sayi_analiz.png'yi açın")
    print("  • Daha fazla detay için: README.md dosyasını okuyun")
    print("  • Parametreleri değiştirmek için: main.py'deki SEED ve BIT_COUNT değişkenlerini düzenleyin")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️ Program kullanıcı tarafından iptal edildi.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Hata: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
