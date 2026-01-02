"""
GÖRSELLEŞTIRME VE ANALİZ SCRIPTI
=================================

Bu script rastgele sayı üreticilerinin çıktısını çeşitli şekillerde
görselleştirir ve detaylı analiz sunar.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import numpy as np
from random_number_generator import (
    LinearCongruentialGenerator,
    MersenneTwisterCustom,
    StatisticalAnalyzer
)
import seaborn as sns


def create_comprehensive_visualization(lcg_bits, mt_bits, lcg_analyzer, mt_analyzer):
    """
    Kapsamlı görselleştirme oluştur.
    
    Args:
        lcg_bits: LCG tarafından üretilen bitler
        mt_bits: Mersenne Twister tarafından üretilen bitler
        lcg_analyzer: LCG analiz nesnesi
        mt_analyzer: Mersenne Twister analiz nesnesi
    """
    
    # Stil ayarla
    plt.style.use('seaborn-v0_8-darkgrid')
    sns.set_palette("husl")
    
    # Ana figür oluştur (2 sütun, 4 satır)
    fig = plt.figure(figsize=(16, 20))
    fig.suptitle('RASTGELE SAYI ÜRETİCİ DETAYLI ANALİZİ', 
                 fontsize=20, fontweight='bold', y=0.995)
    
    gs = GridSpec(4, 2, figure=fig, hspace=0.35, wspace=0.3)
    
    # ============ BÖLÜM 1: BIT DAĞILIMI ============
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    
    # LCG Dağılımı
    lcg_dist = lcg_analyzer.count_distribution()
    colors_lcg = ['#FF6B6B', '#4ECDC4']
    bars1 = ax1.bar(['0 (Sıfır)', '1 (Bir)'], 
                     [lcg_dist['0'], lcg_dist['1']], 
                     color=colors_lcg, alpha=0.7, edgecolor='black', linewidth=2)
    ax1.set_title('LCG: BIT DAĞILIMI', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Sayı', fontsize=11)
    ax1.axhline(y=len(lcg_bits)/2, color='red', linestyle='--', linewidth=2, label='İdeal')
    ax1.legend()
    
    # Yüzde göster
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}\n({height/len(lcg_bits)*100:.2f}%)',
                ha='center', va='bottom', fontweight='bold')
    
    # Mersenne Twister Dağılımı
    mt_dist = mt_analyzer.count_distribution()
    colors_mt = ['#95E1D3', '#F38181']
    bars2 = ax2.bar(['0 (Sıfır)', '1 (Bir)'], 
                     [mt_dist['0'], mt_dist['1']], 
                     color=colors_mt, alpha=0.7, edgecolor='black', linewidth=2)
    ax2.set_title('MERSENNE TWISTER: BIT DAĞILIMI', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Sayı', fontsize=11)
    ax2.axhline(y=len(mt_bits)/2, color='red', linestyle='--', linewidth=2, label='İdeal')
    ax2.legend()
    
    # Yüzde göster
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}\n({height/len(mt_bits)*100:.2f}%)',
                ha='center', va='bottom', fontweight='bold')
    
    # ============ BÖLÜM 2: ARDIŞIK SEKVENSLERİ GÖSTERİM ============
    ax3 = fig.add_subplot(gs[1, 0])
    ax4 = fig.add_subplot(gs[1, 1])
    
    # İlk 500 bit göster (pattern görmek için)
    display_bits = 500
    x = np.arange(display_bits)
    
    # LCG Pattern
    ax3.stem(x, lcg_bits[:display_bits], basefmt=" ", linefmt='C0-', markerfmt='C0o')
    ax3.set_title(f'LCG: İLK {display_bits} BIT SEKVENSİ', fontsize=12, fontweight='bold')
    ax3.set_ylabel('Bit Değeri', fontsize=11)
    ax3.set_ylim(-0.2, 1.2)
    ax3.set_yticks([0, 1])
    ax3.grid(True, alpha=0.3)
    
    # Mersenne Twister Pattern
    ax4.stem(x, mt_bits[:display_bits], basefmt=" ", linefmt='C2-', markerfmt='C2o')
    ax4.set_title(f'MERSENNE TWISTER: İLK {display_bits} BIT SEKVENSİ', fontsize=12, fontweight='bold')
    ax4.set_ylabel('Bit Değeri', fontsize=11)
    ax4.set_ylim(-0.2, 1.2)
    ax4.set_yticks([0, 1])
    ax4.grid(True, alpha=0.3)
    
    # ============ BÖLÜM 3: RUN ANALİZİ ============
    ax5 = fig.add_subplot(gs[2, 0])
    ax6 = fig.add_subplot(gs[2, 1])
    
    # Run'ları hesapla
    def count_run_lengths(bits):
        runs = []
        if len(bits) == 0:
            return runs
        current_run = 1
        for i in range(1, len(bits)):
            if bits[i] == bits[i-1]:
                current_run += 1
            else:
                runs.append(current_run)
                current_run = 1
        runs.append(current_run)
        return runs
    
    lcg_runs = count_run_lengths(lcg_bits[:2000])  # İlk 2000 bitlik
    mt_runs = count_run_lengths(mt_bits[:2000])
    
    # Run uzunluk dağılımı
    max_run = max(max(lcg_runs) if lcg_runs else 1, max(mt_runs) if mt_runs else 1)
    run_bins = range(1, min(max_run + 2, 20))
    
    ax5.hist(lcg_runs, bins=run_bins, alpha=0.7, color='#FF6B6B', edgecolor='black')
    ax5.set_title('LCG: ARDIŞIK DEĞERLERİN UZUNLUĞU', fontsize=12, fontweight='bold')
    ax5.set_xlabel('Run Uzunluğu', fontsize=11)
    ax5.set_ylabel('Frekans', fontsize=11)
    ax5.grid(True, alpha=0.3)
    
    ax6.hist(mt_runs, bins=run_bins, alpha=0.7, color='#4ECDC4', edgecolor='black')
    ax6.set_title('MERSENNE TWISTER: ARDIŞIK DEĞERLERİN UZUNLUĞU', fontsize=12, fontweight='bold')
    ax6.set_xlabel('Run Uzunluğu', fontsize=11)
    ax6.set_ylabel('Frekans', fontsize=11)
    ax6.grid(True, alpha=0.3)
    
    # ============ BÖLÜM 4: ENTROPI VE KALİTE ÖLÇÜTÜ ============
    ax7 = fig.add_subplot(gs[3, 0])
    ax8 = fig.add_subplot(gs[3, 1])
    
    # LCG Kalite Ölçütleri
    lcg_chi_sq, _, _ = lcg_analyzer.chi_square_test()
    lcg_runs, lcg_exp_runs = lcg_analyzer.runs_test()
    lcg_entropy = lcg_analyzer.entropy()
    lcg_autocorr = abs(lcg_analyzer.autocorrelation())
    
    metrics_lcg = ['Entropy\n(Rastgelelik)', 'Chi-Square\n(Dağılım)', 
                   'Run Test\n(Ardışılık)', 'Oto-Korelasyon\n(Bağımsızlık)']
    values_lcg = [
        lcg_entropy,
        1 - min(lcg_chi_sq / 10, 1),  # Normalize edilmiş
        1 - abs((lcg_runs - lcg_exp_runs) / lcg_exp_runs),
        1 - lcg_autocorr
    ]
    
    colors_bar = ['#FF6B6B' if v < 0.8 else '#FFD93D' if v < 0.95 else '#6BCF7F' 
                  for v in values_lcg]
    
    bars = ax7.barh(metrics_lcg, values_lcg, color=colors_bar, alpha=0.8, edgecolor='black', linewidth=2)
    ax7.set_xlim(0, 1)
    ax7.set_title('LCG: KALİTE ÖLÇÜTLERİ', fontsize=12, fontweight='bold')
    ax7.set_xlabel('Kalite Puanı (0-1)', fontsize=11)
    
    # Değerleri göster
    for i, (bar, val) in enumerate(zip(bars, values_lcg)):
        ax7.text(val + 0.02, bar.get_y() + bar.get_height()/2, 
                f'{val:.3f}', va='center', fontweight='bold')
    
    # Mersenne Twister Kalite Ölçütleri
    mt_chi_sq, _, _ = mt_analyzer.chi_square_test()
    mt_runs, mt_exp_runs = mt_analyzer.runs_test()
    mt_entropy = mt_analyzer.entropy()
    mt_autocorr = abs(mt_analyzer.autocorrelation())
    
    values_mt = [
        mt_entropy,
        1 - min(mt_chi_sq / 10, 1),
        1 - abs((mt_runs - mt_exp_runs) / mt_exp_runs),
        1 - mt_autocorr
    ]
    
    colors_bar_mt = ['#FF6B6B' if v < 0.8 else '#FFD93D' if v < 0.95 else '#6BCF7F' 
                     for v in values_mt]
    
    bars_mt = ax8.barh(metrics_lcg, values_mt, color=colors_bar_mt, alpha=0.8, edgecolor='black', linewidth=2)
    ax8.set_xlim(0, 1)
    ax8.set_title('MERSENNE TWISTER: KALİTE ÖLÇÜTLERİ', fontsize=12, fontweight='bold')
    ax8.set_xlabel('Kalite Puanı (0-1)', fontsize=11)
    
    # Değerleri göster
    for i, (bar, val) in enumerate(zip(bars_mt, values_mt)):
        ax8.text(val + 0.02, bar.get_y() + bar.get_height()/2, 
                f'{val:.3f}', va='center', fontweight='bold')
    
    # Açıklama ekle
    fig.text(0.5, 0.01, 
            '🟢 0.95+ Mükemmel | 🟡 0.80-0.95 İyi | 🔴 <0.80 Geliştirilmesi Gerekir',
            ha='center', fontsize=11, style='italic', bbox=dict(boxstyle='round', 
            facecolor='wheat', alpha=0.5))
    
    plt.savefig('rastgele_sayi_analiz.png', dpi=300, bbox_inches='tight')
    print("✓ Grafik kaydedildi: rastgele_sayi_analiz.png")
    
    return fig


def create_frequency_distribution():
    """Frekans dağılımı grafiği oluştur."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle('FREKANS DAĞILIMI ANALİZİ', fontsize=16, fontweight='bold')
    
    # LCG
    lcg = LinearCongruentialGenerator(seed=42)
    lcg_numbers = lcg.generate(100000)
    
    axes[0].hist(lcg_numbers, bins=50, color='#FF6B6B', alpha=0.7, edgecolor='black')
    axes[0].set_title('LCG: ÇIKTI DAĞILIMI', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Değer', fontsize=11)
    axes[0].set_ylabel('Frekans', fontsize=11)
    axes[0].axvline(x=0.5, color='green', linestyle='--', linewidth=2, label='Orta Nokta')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Mersenne Twister
    mt = MersenneTwisterCustom(seed=42)
    mt_numbers = mt.generate(100000)
    
    axes[1].hist(mt_numbers, bins=50, color='#4ECDC4', alpha=0.7, edgecolor='black')
    axes[1].set_title('MERSENNE TWISTER: ÇIKTI DAĞILIMI', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Değer', fontsize=11)
    axes[1].set_ylabel('Frekans', fontsize=11)
    axes[1].axvline(x=0.5, color='green', linestyle='--', linewidth=2, label='Orta Nokta')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('frekans_dagilimi.png', dpi=300, bbox_inches='tight')
    print("✓ Grafik kaydedildi: frekans_dagilimi.png")


def create_sequence_comparison():
    """Sekans karşılaştırması."""
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('SEKANS KARŞILAŞTIRMASI (ilk 1000 bit)', fontsize=16, fontweight='bold')
    
    # Veri oluştur
    lcg = LinearCongruentialGenerator(seed=12345)
    mt = MersenneTwisterCustom(seed=12345)
    
    lcg_bits = lcg.generate_bits(1000)
    mt_bits = mt.generate_bits(1000)
    
    # LCG Sekans
    axes[0, 0].plot(lcg_bits, marker='o', markersize=2, linewidth=0.5, color='#FF6B6B')
    axes[0, 0].set_title('LCG: BIT SEKANSı', fontsize=11, fontweight='bold')
    axes[0, 0].set_ylabel('Bit Değeri', fontsize=10)
    axes[0, 0].set_ylim(-0.1, 1.1)
    axes[0, 0].grid(True, alpha=0.3)
    
    # Mersenne Twister Sekans
    axes[0, 1].plot(mt_bits, marker='o', markersize=2, linewidth=0.5, color='#4ECDC4')
    axes[0, 1].set_title('MERSENNE TWISTER: BIT SEKANSı', fontsize=11, fontweight='bold')
    axes[0, 1].set_ylabel('Bit Değeri', fontsize=10)
    axes[0, 1].set_ylim(-0.1, 1.1)
    axes[0, 1].grid(True, alpha=0.3)
    
    # LCG 2B Görselleştirilme (Scatter)
    x = lcg_bits[:-1]
    y = lcg_bits[1:]
    axes[1, 0].scatter(x, y, alpha=0.3, s=10, color='#FF6B6B')
    axes[1, 0].set_title('LCG: ARDIŞIK BITLER KORELASYONU', fontsize=11, fontweight='bold')
    axes[1, 0].set_xlabel('n. Bit', fontsize=10)
    axes[1, 0].set_ylabel('n+1. Bit', fontsize=10)
    axes[1, 0].set_xlim(-0.1, 1.1)
    axes[1, 0].set_ylim(-0.1, 1.1)
    axes[1, 0].grid(True, alpha=0.3)
    
    # Mersenne Twister 2B Görselleştirilme
    x = mt_bits[:-1]
    y = mt_bits[1:]
    axes[1, 1].scatter(x, y, alpha=0.3, s=10, color='#4ECDC4')
    axes[1, 1].set_title('MERSENNE TWISTER: ARDIŞIK BITLER KORELASYONU', fontsize=11, fontweight='bold')
    axes[1, 1].set_xlabel('n. Bit', fontsize=10)
    axes[1, 1].set_ylabel('n+1. Bit', fontsize=10)
    axes[1, 1].set_xlim(-0.1, 1.1)
    axes[1, 1].set_ylim(-0.1, 1.1)
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('sekans_karsilastirmasi.png', dpi=300, bbox_inches='tight')
    print("✓ Grafik kaydedildi: sekans_karsilastirmasi.png")


def create_statistical_comparison_chart():
    """İstatistiksel karşılaştırma tablosu."""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Veri al
    lcg = LinearCongruentialGenerator(seed=42)
    mt = MersenneTwisterCustom(seed=42)
    
    lcg_bits = lcg.generate_bits(10000)
    mt_bits = mt.generate_bits(10000)
    
    lcg_analyzer = StatisticalAnalyzer(lcg_bits)
    mt_analyzer = StatisticalAnalyzer(mt_bits)
    
    # Metrikler
    lcg_dist = lcg_analyzer.count_distribution()
    mt_dist = mt_analyzer.count_distribution()
    
    lcg_chi_sq, _, _ = lcg_analyzer.chi_square_test()
    mt_chi_sq, _, _ = mt_analyzer.chi_square_test()
    
    lcg_entropy = lcg_analyzer.entropy()
    mt_entropy = mt_analyzer.entropy()
    
    lcg_autocorr = lcg_analyzer.autocorrelation()
    mt_autocorr = mt_analyzer.autocorrelation()
    
    # Tablo verileri
    table_data = [
        ['Metrik', 'LCG', 'Mersenne Twister', 'İdeal'],
        ['0 Sayısı', f"{lcg_dist['0']}", f"{mt_dist['0']}", f"{len(lcg_bits)//2}"],
        ['1 Sayısı', f"{lcg_dist['1']}", f"{mt_dist['1']}", f"{len(lcg_bits)//2}"],
        [f'0 Yüzdesi', f"{100*lcg_dist['0']/len(lcg_bits):.2f}%", 
         f"{100*mt_dist['0']/len(mt_bits):.2f}%", "50.00%"],
        [f'1 Yüzdesi', f"{100*lcg_dist['1']/len(lcg_bits):.2f}%", 
         f"{100*mt_dist['1']/len(mt_bits):.2f}%", "50.00%"],
        ['Entropy', f"{lcg_entropy:.6f}", f"{mt_entropy:.6f}", "1.000000"],
        ['Chi-Square', f"{lcg_chi_sq:.6f}", f"{mt_chi_sq:.6f}", "<3.841"],
        ['Oto-Korelasyon', f"{lcg_autocorr:.6f}", f"{mt_autocorr:.6f}", "≈0.000000"],
    ]
    
    # Tablo oluştur
    ax.axis('tight')
    ax.axis('off')
    
    table = ax.table(cellText=table_data, cellLoc='center', loc='center',
                    colWidths=[0.3, 0.2, 0.25, 0.25])
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2.5)
    
    # Header stilini ayarla
    for i in range(4):
        table[(0, i)].set_facecolor('#4ECDC4')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Satır renklerini ayarla
    for i in range(1, len(table_data)):
        for j in range(4):
            if i % 2 == 0:
                table[(i, j)].set_facecolor('#F0F0F0')
            else:
                table[(i, j)].set_facecolor('#FFFFFF')
    
    plt.title('İSTATİSTİKSEL KALİTE KARŞILAŞTIRMASI', 
             fontsize=14, fontweight='bold', pad=20)
    
    plt.savefig('istatistiksel_karsilastirma.png', dpi=300, bbox_inches='tight')
    print("✓ Grafik kaydedildi: istatistiksel_karsilastirma.png")


if __name__ == "__main__":
    print("\n" + "█"*70)
    print("VİZÜALLEŞTİRME VE ANALİZ BAŞLATILIYOR")
    print("█"*70 + "\n")
    
    # Veri oluştur
    print("[1/4] Veri oluşturuluyor...")
    lcg_bits, mt_bits, lcg_analyzer, mt_analyzer = (
        LinearCongruentialGenerator(seed=42).generate_bits(10000),
        MersenneTwisterCustom(seed=42).generate_bits(10000),
        StatisticalAnalyzer(LinearCongruentialGenerator(seed=42).generate_bits(10000)),
        StatisticalAnalyzer(MersenneTwisterCustom(seed=42).generate_bits(10000))
    )
    
    # Kapsamlı analiz
    print("[2/4] Kapsamlı analiz grafiği oluşturuluyor...")
    lcg_bits_full = LinearCongruentialGenerator(seed=42).generate_bits(10000)
    mt_bits_full = MersenneTwisterCustom(seed=42).generate_bits(10000)
    create_comprehensive_visualization(lcg_bits_full, mt_bits_full,
                                       StatisticalAnalyzer(lcg_bits_full),
                                       StatisticalAnalyzer(mt_bits_full))
    
    # Frekans dağılımı
    print("[3/4] Frekans dağılımı grafiği oluşturuluyor...")
    create_frequency_distribution()
    
    # Sekans karşılaştırması
    print("[4/4] Sekans karşılaştırması grafiği oluşturuluyor...")
    create_sequence_comparison()
    
    # İstatistiksel tablo
    print("[Ekstra] İstatistiksel karşılaştırma tablosu oluşturuluyor...")
    create_statistical_comparison_chart()
    
    print("\n" + "█"*70)
    print("✓ TÜM GÖRSELLEŞTIRMELER BAŞARIYLA TAMAMLANDI!")
    print("█"*70)
    print("\nÜretilen dosyalar:")
    print("  1. rastgele_sayi_analiz.png - Kapsamlı analiz")
    print("  2. frekans_dagilimi.png - Frekans dağılımı")
    print("  3. sekans_karsilastirmasi.png - Sekans karşılaştırması")
    print("  4. istatistiksel_karsilastirma.png - İstatistiksel tablo")
