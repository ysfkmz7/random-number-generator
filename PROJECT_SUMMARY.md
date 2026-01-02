# PROJE ÖZET BİLGİLERİ

## 📊 Proje Hakkında

**Rastgele Sayı Üreteci (Random Number Generator)** - İstatistiksel kalitesi yüksek rastgele sayılar üretme ve analiz sistemi.

## 🎯 Başlıca Özellikler

- ✅ **Linear Congruential Generator (LCG)**: Hızlı ve basit algoritma
- ✅ **Mersenne Twister**: Yüksek kaliteli, uzun periyotlu algoritma
- ✅ **İstatistiksel Testler**: Chi-Square, Entropy, Runs Test, Oto-Korelasyon
- ✅ **Detaylı Görselleştirmeler**: 4 farklı grafik/tablo
- ✅ **Kapsamlı Dokumentasyon**: Pseudokod, örnekler, teorik açıklamalar

## 📁 Dosya Yapısı

```
randomsayi/
├── random_number_generator.py    # Ana algoritma ve analiz sınıfları (400+ satır)
├── visualization_analysis.py     # Görselleştirme scripti (400+ satır)
├── main.py                       # Ana program (200+ satır)
├── examples.py                   # 8 pratik örnek
├── README.md                     # Kapsamlı dokümantasyon (700+ satır)
├── requirements.txt              # Bağımlılıklar
├── .gitignore                    # Git ignore kuralları
└── [Output]
    ├── rastgele_sayi_analiz.png              # Kapsamlı analiz (4 bölüm)
    ├── frekans_dagilimi.png                  # 0-1 dağılımı
    ├── sekans_karsilastirmasi.png            # Sekans gösterimi
    └── istatistiksel_karsilastirma.png       # Tablo gösterimi
```

## 🚀 Hızlı Başlangıç

```bash
# 1. Bağımlılıkları yükle
pip install -r requirements.txt

# 2. Ana programı çalıştır
python main.py

# 3. Örnekleri incele
python examples.py

# 4. Grafikler oluşacak:
# - rastgele_sayi_analiz.png
# - frekans_dagilimi.png
# - sekans_karsilastirmasi.png
# - istatistiksel_karsilastirma.png
```

## 📊 Proje Sonuçları

### Linear Congruential Generator (LCG) - 10,000 Bit Test
- 0'lar: 4947 (49.47%)
- 1'ler: 5053 (50.53%)
- Chi-Square: 1.1236 ✓ (< 3.841)
- Entropy: 0.999919 ✓ (çok iyi)
- Oto-Korelasyon: -0.024015 ✓ (bağımsız)
- Runs Test: 5120 vs 5000.44 (uygun)

### Mersenne Twister - 10,000 Bit Test
- 0'lar: 5052 (50.52%)
- 1'ler: 4948 (49.48%)
- Chi-Square: 1.0816 ✓ (< 3.841)
- Entropy: 0.999922 ✓ (çok iyi)
- Oto-Korelasyon: -0.005209 ✓ (bağımsız)
- Runs Test: 5026 vs 5000.46 (uygun)

**SONUÇ**: Her iki algoritma da kurallara uygun rastgele sayılar üretmektedir.

## 🔧 Teknoloji Stack

| Teknoloji | Kullanım |
|-----------|----------|
| Python 3.8+ | Programlama dili |
| NumPy | Matematiksel işlemler |
| Matplotlib | Temel grafikler |
| Seaborn | Gelişmiş görselleştirme |

## 📚 İçerik Özet

### random_number_generator.py
- `LinearCongruentialGenerator`: LCG implementasyonu
- `MersenneTwisterCustom`: MT19937 implementasyonu
- `StatisticalAnalyzer`: 5 istatistiksel test
- Detaylı pseudokod ve açıklamalar

### visualization_analysis.py
- Kapsamlı analiz grafiği (4 bölüm)
- Frekans dağılımı
- Sekans karşılaştırması
- İstatistiksel tablo

### main.py
- 3 aşamalı program akışı
- Otomatik grafik oluşturma
- Özet rapor

### examples.py
- 8 pratik örnek
- Zar simulasyonu
- Madeni para simulasyonu
- Monte Carlo Pi tahmini

### README.md
- 700+ satır detaylı dokumentasyon
- Algoritma açıklaması
- İstatistiksel testler
- Kullanım örnekleri
- FAQ bölümü

## 🎓 Öğrenme Çıktıları

Bu proje sayesinde şunları öğreneceksiniz:
- ✓ PRNG algoritmaları nasıl çalışır
- ✓ İstatistiksel testlerin uygulanması
- ✓ Algoritmaları karşılaştırma yöntemleri
- ✓ Python ile bilimsel programlama
- ✓ Veri görselleştirme teknikleri
- ✓ Pseudokod yazma
- ✓ Performans analizi

## 🏆 Proje Kalitesi

- **Kod Kalitesi**: Yüksek (docstrings, yorumlar, type hints)
- **Dokümantasyon**: Çok ayrıntılı (700+ satır README)
- **Örnekler**: 8 farklı kullanım senaryosu
- **Görselleştirme**: 4 kapsamlı grafik
- **Test**: İstatistiksel kalite testi başarılı

## 💾 Kullanımı Kolay

Tüm kod en basit şekilde yazılmış:
- Anlaşılır değişken isimleri
- Detaylı comentler
- Pseudokod ile açıklama
- Schematik tasarım

## 🌟 Özellikleri

✨ **Detaylı**: Her şey açıklanmıştır
✨ **Pratik**: Hazır kullanıma sunulmuş
✨ **Kapsamlı**: Baştan sona tüm detaylar
✨ **Professional**: GitHub'a hazır
✨ **Eğitici**: Öğrenmek için ideal

## 📖 GitHub'a Yüklemek İçin

```bash
git init
git add .
git commit -m "Rastgele Sayı Üreteci - Detaylı Analiz Sistemi"
git remote add origin https://github.com/YOUR_USERNAME/randomsayi.git
git push -u origin main
```

## 📞 İletişim Bilgileri

Proje GitHub'a hazır durumda.

---

**Oluşturma Tarihi**: 2 Ocak 2026
**Sürüm**: 1.0
**Python Versiyonu**: 3.8+
**Lisans**: MIT (dilersen ekleyebilirsin)
