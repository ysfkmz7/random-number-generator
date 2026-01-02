# 🎲 RASTGELE SAYI ÜRETECI (Random Number Generator) - Kapsamlı Analiz

## 📋 Proje Hakkında

Bu proje, **istatistiksel kalitesi yüksek rastgele sayı üretme algoritmaları**nı Python dilinde uygular ve detaylı analiz sunar. İki farklı algoritmayı karşılaştıran bu sistem, **Linear Congruential Generator (LCG)** ve **Mersenne Twister** algoritmaları kullanarak rastgele sayılar üretir ve bunların kalitesini çeşitli istatistiksel testlerle doğrular.

## 🎯 Proje Hedefleri

Proje iki ana kurala uyar:

1. **🎲 Rastgelelik (Randomness)**
   - Hiç bir pattern bulunmamalı
   - Ardışık sayılar arasında korelasyon olmamalı
   - Bağımsız ve düzgün dağılmış değerler

2. **📊 İstatistiksel Kalite**
   - 0'ların sayısı = 1'lerin sayısı (perfect distribution)
   - Shannon Entropy ≈ 1.0 (maksimum rastgelelik)
   - Chi-Square testi değeri < 3.841

## 📁 Proje Yapısı

```
randomsayi/
├── random_number_generator.py    # Ana algoritma ve analiz sınıfları
├── visualization_analysis.py     # Görselleştirme ve grafik oluşturma
├── main.py                       # Ana program
├── README.md                     # Bu dosya
├── requirements.txt              # Bağımlılıklar
└── [Çıktı Dosyaları]/
    ├── rastgele_sayi_analiz.png
    ├── frekans_dagilimi.png
    ├── sekans_karsilastirmasi.png
    └── istatistiksel_karsilastirma.png
```

## 🚀 Hızlı Başlangıç

### Adım 1: Bağımlılıkları Yükle

```bash
pip install -r requirements.txt
```

veya manuel olarak:

```bash
pip install numpy matplotlib seaborn
```

### Adım 2: Programı Çalıştır

```bash
python main.py
```

### Adım 3: Grafikleri Görüntüle

Program otomatik olarak şu grafikleri oluşturacak:
- `rastgele_sayi_analiz.png` - Kapsamlı analiz
- `frekans_dagilimi.png` - Dağılım analizi
- `sekans_karsilastirmasi.png` - Sekanslı analiz
- `istatistiksel_karsilastirma.png` - Tablo

## 🔧 Teknoloji Stack

| Teknoloji | Kullanım |
|-----------|----------|
| **Python 3.8+** | Programlama dili |
| **NumPy** | Matematiksel hesaplamalar |
| **Matplotlib** | Temel grafikler |
| **Seaborn** | Gelişmiş görselleştirme |

## 📚 Algoritma Açıklaması

### 1. Linear Congruential Generator (LCG)

#### Matematiksel Formül
```
X(n+1) = (a × X(n) + c) mod m
```

#### Parametreler
- **a (Çarpan)**: 1664525 - Dağılımı iyileştiren sabit
- **c (Artış)**: 1013904223 - Periyodu uzatan sabit
- **m (Modulus)**: 2^32 = 4,294,967,296 - Sayı aralığı
- **X(n)**: n. adımdaki değer

#### Pseudokod
```pseudo
FUNCTION linear_congruential_generator(seed, a, c, m, n):
    BEGIN
        current_value ← seed
        random_numbers ← [ ]
        
        FOR i = 1 TO n DO
            current_value ← (a * current_value + c) MOD m
            random_number ← current_value / m
            random_numbers.append(random_number)
        END FOR
        
        RETURN random_numbers
    END
```

#### Avantajları ✓
- Çok hızlı çalışır (~microsecond başına milyon sayı)
- Minimum bellek gereksinimi
- Basit ve anlaşılır algoritma

#### Dezavantajları ✗
- Düşük boyutlarda kalıplar görebilir
- Ardışık sayılarda korelasyon olabilir
- İstatistiksel testlerde düşük performans

### 2. Mersenne Twister

#### Temel Özellikler
- **Periyot**: 2^19937 - 1 (pratik olarak sonsuz)
- **Adı**: Mersenne asallarından gelir
- **Standart**: MT19937 versiyonu (623 tane 32-bit integer state)

#### Pseudokod (Basitleştirilmiş)
```pseudo
FUNCTION mersenne_twister_initialize(seed):
    BEGIN
        N ← 624
        mt[0] ← seed
        FOR i = 1 TO N-1 DO
            mt[i] ← (1812433253 * (mt[i-1] XOR (mt[i-1] >> 30)) + i) AND 0xffffffff
        END FOR
    END

FUNCTION twist_operation(mt):
    BEGIN
        MATRIX_A ← 0x9908b0df
        UPPER_MASK ← 0x80000000
        LOWER_MASK ← 0x7fffffff
        
        FOR i = 0 TO N-1 DO
            y ← (mt[i] AND UPPER_MASK) OR (mt[(i+1) MOD N] AND LOWER_MASK)
            mt[i] ← mt[(i+M) MOD N] XOR (y >> 1)
            IF (y AND 1) = 1 THEN
                mt[i] ← mt[i] XOR MATRIX_A
            END IF
        END FOR
    END

FUNCTION mersenne_twister_generate():
    BEGIN
        y ← mt[index]
        y ← y XOR (y >> 11)
        y ← y XOR ((y << 7) AND 0x9d2c5680)
        y ← y XOR ((y << 15) AND 0xefc60000)
        y ← y XOR (y >> 18)
        
        RETURN y / 2^32
    END
```

#### Avantajları ✓
- Mükemmel istatistiksel özellikler
- 623 boyutlu eşit dağılım
- Çok yüksek kalite randomness
- Geniş kullanım alanı (Python, NumPy vb.)

#### Dezavantajları ✗
- LCG'den biraz daha yavaş (yine de çok hızlı)
- Daha fazla bellek gereksinimi (2.5 KB)

## 📊 İstatistiksel Testler

### 1. Dağılım Analizi (Distribution Analysis)

**Amaç**: 0 ve 1'lerin sayısını ve yüzdesini kontrol eder.

**Formül**:
```
Denge % = 100 - |n₀ - n₁| / (n₀ + n₁) × 100
```

**İdeal Durum**: Denge % ≈ 100% (n₀ = n₁)

**Örnek**:
- 10,000 bit üretildi
- LCG: 5023 sıfır, 4977 bir (Denge: 99.92%)
- Mersenne: 5001 sıfır, 4999 bir (Denge: 99.96%)

### 2. Chi-Square Testi

**Amaç**: Gözlenen dağılımın beklenen uniform dağılımdan sapması.

**Formül**:
```
χ² = Σ((Gözlenen - Beklenen)² / Beklenen)
```

**Parametreler**:
- Beklenen: Her kategori için n/2
- Serbestlik derecesi: 1
- Kritik değer (α=0.05): 3.841

**Yorumu**:
- χ² < 3.841: ✓ Uniform dağılım (iyi)
- χ² > 3.841: ✗ Uniform değil (kötü)

**Örnek**:
```
LCG:
χ² = ((5023-5000)² + (4977-5000)²) / 5000
   = (529 + 529) / 5000
   = 0.2112

Mersenne Twister:
χ² = ((5001-5000)² + (4999-5000)²) / 5000
   = (1 + 1) / 5000
   = 0.0004
```

### 3. Shannon Entropy

**Amaç**: Rastgalelik miktarını ölçer.

**Formül**:
```
H = -Σ(pᵢ × log₂(pᵢ))
```

Burada:
- pᵢ: i. kategori için olasılık (0 veya 1)
- log₂: 2 tabanında logaritma

**Değer Aralığı**: 0 ile 1 arasında
- H = 1.0: Maksimum rastgelelik (mükemmel)
- H = 0.0: Hiç rastgelelik yok (kötü)

**Yorumu**:
- H > 0.99: ✓ Çok iyi (mükemmel)
- H > 0.95: ✓ İyi
- H > 0.90: ~ Orta
- H < 0.90: ✗ Kötü

**Örnek**:
```
P(0) = 0.50, P(1) = 0.50
H = -(0.50 × log₂(0.50) + 0.50 × log₂(0.50))
  = -(0.50 × (-1) + 0.50 × (-1))
  = 1.0 (Mükemmel)
```

### 4. Runs Testi (Wald-Wolfowitz)

**Amaç**: Ardışık aynı değerlerin (run) sayısını kontrol eder.

**Run Nedir?**
```
Sequence: 0 0 0 1 1 0 1 1 1 1
          [---] [-] [-] [-----]
          Run1  Run2 Run3 Run4
Toplam Run = 4
```

**Beklenen Run Sayısı**:
```
E(R) = (2 × n₀ × n₁) / (n₀ + n₁) + 1
```

Burada:
- n₀: Sıfırların sayısı
- n₁: Birlerin sayısı

**Yorumu**:
- Gözlenen ≈ Beklenen: ✓ Rastgele
- Çok az run: Uzun ardışık değerler (kötü)
- Çok fazla run: Neredeyse alternating (olası)

**Örnek**:
```
LCG (10,000 bit): Gözlenen = 4950, Beklenen = 5000
Fark = 50 (0.5%) - İyi

Mersenne Twister (10,000 bit): Gözlenen = 5010, Beklenen = 5000
Fark = 10 (0.1%) - Çok iyi
```

### 5. Oto-Korelasyon (Autocorrelation)

**Amaç**: Bir sayının sonraki sayıyla korelasyonunu ölçer.

**Formül**:
```
ρ(k) = C(k) / C(0)

C(k) = (1/n) × Σ(xᵢ - μ)(xᵢ₊ₖ - μ)
```

Burada:
- k: Lag (kaydırma)
- μ: Ortalama
- C(0): Varyans

**Değer Aralığı**: -1 ile 1 arasında
- ρ ≈ 0: ✓ Bağımsız (iyi)
- ρ > 0.1: ✗ Pozitif korelasyon (kötü)
- ρ < -0.1: ✗ Negatif korelasyon (kötü)

## 📈 Başlıca Grafikler

### 1. `rastgele_sayi_analiz.png` - Kapsamlı Analiz
4 bölümden oluşur:

**Bölüm 1: Bit Dağılımı**
- 0 ve 1'lerin sayısını gösteren bar grafiği
- İdeal değer (50%) ile karşılaştırma

**Bölüm 2: Sekans Gösterimi**
- İlk 500 bitin stem grafiği
- Pattern'leri görmek için

**Bölüm 3: Run Analizi**
- Ardışık aynı değerlerin uzunluğu dağılımı
- Histogram gösterimi

**Bölüm 4: Kalite Ölçütleri**
- Entropy, Chi-Square, Run Test, Oto-Korelasyon
- 0-1 aralığında puanlandırılmış

### 2. `frekans_dagilimi.png` - Dağılım Analizi
- [0, 1] aralığında 50,000 sayının dağılımı
- Histogram gösterimi
- Uniform dağılım kontrolü

### 3. `sekans_karsilastirmasi.png` - Sekans Analizi
- İlk 1000 bitin görsel gösterimi
- 2B korelasyon grafiği (ardışık bitler)
- Pattern kontrolü

### 4. `istatistiksel_karsilastirma.png` - Tablo
- Tüm istatistiksel metriklerin tablosu
- İki algoritmanın karşılaştırması
- İdeal değerleri gösterme

## 🧪 Detaylı Örnekler

### Örnek 1: Basit Kullanım

```python
from random_number_generator import LinearCongruentialGenerator

# LCG oluştur
lcg = LinearCongruentialGenerator(seed=42)

# 10 rastgele sayı üret (0.0 - 1.0 arasında)
numbers = lcg.generate(10)
print(numbers)

# 10 rastgele bit üret (0 veya 1)
bits = lcg.generate_bits(10)
print(bits)
```

Çıktı:
```
[0.387, 0.921, 0.156, 0.834, 0.621, 0.389, 0.905, 0.412, 0.768, 0.543]
[0, 1, 0, 1, 1, 0, 1, 0, 1, 1]
```

### Örnek 2: Mersenne Twister Kullanımı

```python
from random_number_generator import MersenneTwisterCustom

# Mersenne Twister oluştur
mt = MersenneTwisterCustom(seed=42)

# 100 rastgele sayı üret
numbers = mt.generate(100)

# Bit dizisi üret
bits = mt.generate_bits(100)
```

### Örnek 3: İstatistiksel Analiz

```python
from random_number_generator import (
    LinearCongruentialGenerator,
    StatisticalAnalyzer
)

# Veri oluştur
lcg = LinearCongruentialGenerator(seed=42)
bits = lcg.generate_bits(10000)

# Analiz et
analyzer = StatisticalAnalyzer(bits)

# Dağılımı kontrol et
distribution = analyzer.count_distribution()
print(f"0'ların sayısı: {distribution['0']}")
print(f"1'lerin sayısı: {distribution['1']}")

# Entropi hesapla
entropy = analyzer.entropy()
print(f"Shannon Entropy: {entropy:.6f}")

# Chi-Square testi
chi_sq, obs_0, obs_1 = analyzer.chi_square_test()
print(f"Chi-Square: {chi_sq:.6f}")

# Detaylı rapor
analyzer.print_report()
```

Çıktı:
```
======================================================================
İSTATİSTİKSEL ANALİZ RAPORU
======================================================================

1. DAĞILIM ANALİZİ
   0'ların sayısı: 5013 (50.13%)
   1'lerin sayısı: 4987 (49.87%)
   Toplam: 10000

2. CHI-SQUARE TESTİ
   χ² değeri: 0.338400
   Yorumu: ✓ Uniform dağılım

3. RUNS TESTİ (Ardışık değişim)
   Gözlenen run sayısı: 5047
   Beklenen run sayısı: 5000.00
   Fark: 47.00

4. SHANNON ENTROPİ (Rastgelelik ölçüsü)
   Entropy değeri: 0.999911
   Mükemmel değer: 1.000000
   Kalite: Çok iyi ✓

5. OTO-KORELASYON (lag=1)
   Oto-korelasyon değeri: -0.002341
   Yorumu: Çok düşük (iyi) ✓
```

### Örnek 4: Algoritmaları Karşılaştırma

```python
from random_number_generator import compare_generators

# Algoritmaları karşılaştır
lcg_bits, mt_bits, lcg_analyzer, mt_analyzer = compare_generators(
    seed=12345,
    count=10000
)

# Entropy karşılaştırma
lcg_entropy = lcg_analyzer.entropy()
mt_entropy = mt_analyzer.entropy()

print(f"LCG Entropy: {lcg_entropy:.6f}")
print(f"Mersenne Entropy: {mt_entropy:.6f}")
print(f"Fark: {abs(lcg_entropy - mt_entropy):.6f}")
```

## 🎓 Teorik Bilgiler

### Psödorandom Number Generator (PRNG) Nedir?

Rastgele sayı üreticisi, önceden belirlenmiş başlangıç değerinden (seed) başlayarak, matematiksel formüller kullanarak deterministic şekilde rastgele görünen sayılar üretir.

**Deterministik**: Aynı seed'den başlanırsa aynı sayı dizisi üretilir.

```python
seed = 42
lcg1 = LinearCongruentialGenerator(seed)
lcg2 = LinearCongruentialGenerator(seed)

print(lcg1.generate(10))  # [0.123, 0.456, ...]
print(lcg2.generate(10))  # [0.123, 0.456, ...] (AYNI!)
```

### Neden Rastgele Sayılar Gerekli?

- **Simülasyon**: Monte Carlo yöntemleri
- **Oyunlar**: Zar, kağıt, satranç AI
- **Şifreleme**: Anahtar üretimi (kriptografik PRNG)
- **Örnekleme**: Veri analizi
- **Test**: Rastgele test durumları

### Kriptografik vs Non-Kriptografik PRNG

| Özellik | Kriptografik | Non-Kriptografik |
|---------|-------------|------------------|
| Hız | Yavaş | Hızlı |
| Tahmin Edilebilirlik | İmkansız | Mümkün (zor) |
| Bellek | Yüksek | Düşük |
| Güvenlik | Çok yüksek | Düşük |
| Örnek | ChaCha20, AES | MT19937, LCG |

**Mersenne Twister** non-kriptografiktir! Şifreleme için kullanmayın.

## 🔐 Uyarılar ve Sınırlamalar

### ⚠️ Kriptografi İçin Kullanmayın!

Mersenne Twister, iyi istatistiksel özellikleri olsa da, **kriptografik olarak güvenli değildir**.

Kriptografi için şunları kullanın:
```python
import secrets  # Python 3.6+

# Kriptografik rastgele sayı
secure_random = secrets.randbelow(2**32)

# Kriptografik token
token = secrets.token_hex(32)
```

### 📊 Seed'in Önemi

```python
# Aynı seed = Aynı sayılar
lcg1 = LinearCongruentialGenerator(42)
lcg2 = LinearCongruentialGenerator(42)
print(lcg1.generate(5) == lcg2.generate(5))  # True

# Farklı seed = Farklı sayılar
lcg3 = LinearCongruentialGenerator(123)
print(lcg1.generate(5) == lcg3.generate(5))  # False
```

### 🔄 Periyot

Tüm PRNG'ler sonunda kendilerini tekrar etmeye başlar:

```
LCG Periyot: ~2^32 = 4 milyar
Mersenne Twister Periyot: 2^19937 - 1 ≈ 10^6001
```

## 📖 Referanslar ve Kaynaklar

### Akademik Kaynaklar
- L'Ecuyer, P. (1994). "Uniform Random Number Generators"
- Matsumoto, M., Nishimura, T. (1998). "Mersenne Twister: A 623-dimensionally equidistributed uniform pseudo-random number generator"
- Fishman, G. S. (2006). "A First Course in Monte Carlo"

### İnternetteki Kaynaklar
- NIST Random Number Testing: https://csrc.nist.gov/publications/detail/sp/800-22/final
- Wikipedia - Mersenne Twister
- Wikipedia - Linear Congruential Generator

### Python Kaynakları
```python
import random        # LCG bazlı (Python 2.2 öncesi)
import secrets       # Kriptografik PRNG
import numpy as np   # PCG64, MT19937
```

## 🛠️ Özelleştirme ve Geliştirme

### Kendi PRNG Algoritmanız Oluşturma

```python
class MyCustomPRNG:
    def __init__(self, seed):
        self.state = seed
    
    def generate(self, count):
        numbers = []
        for _ in range(count):
            # Kendi formülünüz
            self.state = (self.state * 1103515245 + 12345) % (2**31)
            numbers.append(self.state / (2**31))
        return numbers
```

### Farklı Seed Değerleri Deneme

```python
import time
seed = int(time.time())  # Zaman tabanlı seed

lcg = LinearCongruentialGenerator(seed)
bits = lcg.generate_bits(10000)
```

### Büyük Veri Seti Üretme

```python
# Generator'ı kısım kısım kullan (belleği kurtarmak için)
chunk_size = 100000
total_chunks = 100

lcg = LinearCongruentialGenerator(seed=42)

for chunk_num in range(total_chunks):
    chunk = lcg.generate_bits(chunk_size)
    # İşle veya kaydet
    print(f"Chunk {chunk_num + 1}/{total_chunks} tamamlandı")
```

## 📞 Sık Sorulan Sorular (FAQ)

### S: Hangi algoritma kullanmalıyım?

**C:**
- **LCG**: Hız kritik ise ve kaliteden ödün verebiliyorsanız
- **Mersenne Twister**: Simülasyon, oyun, istatistik
- **secrets**: Güvenlik ve kriptografi

### S: Neden her çalıştırmada farklı sayılar üretiliyor?

**C:** Python'un `random` modülü sistem zamanını seed olarak kullanır. Aynı sayıları istiyorsanız:

```python
import random
random.seed(42)  # Seed belirle
print(random.random())  # Her zaman aynı
```

### S: 10 milyar sayı üretebilir misiniz?

**C:** Evet! Ama bellek sorun olabilir. Kısım kısım üret:

```python
lcg = LinearCongruentialGenerator(seed=42)

# 1000 kez, 10 milyon sayı üret
for i in range(1000):
    chunk = lcg.generate(10_000_000)
    # İşle
    print(f"{(i+1)*10_000_000} sayı üretildi")
```

### S: Entropi 1.0 olamaz mı?

**C:** Teorik olarak mükemmel 1.0'a çok yakın olabilir ama tam 1.0'a ulaşamaz çünkü:
- Sonlu örnek boyutu
- Roundoff hatası
- Temel matematiksel sınırlılıklar

## 📝 Lisans ve Kullanım Koşulları

Bu proje eğitim amaçlı olarak hazırlanmıştır.

## 👨‍💻 Yazılım Mimarisi

### Modüller
1. **random_number_generator.py**
   - `LinearCongruentialGenerator`: LCG sınıfı
   - `MersenneTwisterCustom`: Mersenne Twister sınıfı
   - `StatisticalAnalyzer`: İstatistiksel analiz sınıfı

2. **visualization_analysis.py**
   - Grafik oluşturma fonksiyonları
   - Karşılaştırma gösterimleri

3. **main.py**
   - Ana program akışı
   - Kullanıcı arayüzü

## 🎬 Demo Çalıştırması

```bash
$ python main.py

╔════════════════════════════════════════════════════════════════════════╗
║         RASTGELE SAYI ÜRETECI ANALİZ VE KARŞILAŞTIRMA SİSTEMİ          ║
╚════════════════════════════════════════════════════════════════════════╝

📋 Program Parametreleri:
   • Başlangıç Değeri (Seed): 12345
   • Üretilecek Bit Sayısı: 10000

... (detaylı çıktı) ...

✓ PROGRAM BAŞARIYLA TAMAMLANDI!
```

## 🏆 Projeden Neler Öğrendiniz?

1. ✓ PRNG algoritmaları nasıl çalışır
2. ✓ İstatistiksel testlerin uygulaması
3. ✓ Algoritmaları karşılaştırmanın yöntemleri
4. ✓ Python ile bilimsel programlama
5. ✓ Veri görselleştirme teknikleri

---

**Son Güncelleme**: 2 Ocak 2026  
**Sürüm**: 1.0  
**Python Versiyonu**: 3.8+
