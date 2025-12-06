# Şarap Kalitesi Analizi

## 📌 Giriş
Bu proje, Portekiz kırmızı "Vinho Verde" şaraplarının fizikokimyasal ölçümlerini içeren **Şarap Kalitesi Veri Seti**'ni analiz eder.  
Veri seti, çeşitli kimyasal bileşenlerin genel şarap kalitesini nasıl etkilediğini açıklar.  
Hem **sınıflandırma** hem de **regresyon** görevleri için kullanılabilir.

### Veri Seti Özellikleri
Veri seti aşağıdaki sütunları içerir:

1. sabit asitlik (fixed acidity)
2. uçucu asitlik (volatile acidity)
3. sitrik asit (citric acid)
4. artık şeker (residual sugar)
5. klorürler (chlorides)
6. serbest sülfür dioksit (free sulfur dioxide)
7. toplam sülfür dioksit (total sulfur dioxide)
8. yoğunluk (density)
9. pH
10. sülfatlar (sulphates)
11. alkol (alcohol)
12. kalite (quality) (hedef değişken)

### Çalışma Planı
- Veri setini analiz et ve keşfet
- Özellik dağılımlarını ve ilişkilerini görselleştir
- Şarap kalitesiyle ilgili içgörüler çıkar

---

## 📊 Keşifsel Veri Analizi (EDA) – Nihai Sonuçlar ve İçgörüler

### 1. Veri Seti Genel Bakış
- **Toplam Kayıt:** 1.599 şarap örneği
- **Toplam Özellik:** 11 fizikokimyasal özellik + 1 hedef değişken
- **Eksik Değer:** Yok (tam veri seti)
- **Yinelenen Satırlar:** Mevcut → kaldırılması önerilir
- **Kalite Aralığı:** 3 ile 8 arası

---

### 2. Şarap Kalitesi Dağılımı
- **En Yaygın Kaliteler:** 5 ve 6
- **En Düşük Kalite:** 3
- **En Yüksek Kalite:** 8
- Kalite değişkeni **normale benzer bir dağılım** gösterir, çoğu şarap ortalama puan almıştır.

---

## ⭐ 3. Temel Bulgular — Şarap Kalitesini Etkileyen Faktörler

### 🔼 3.1 Yüksek Etkili Özellikler (Pozitif Korelasyon)
#### **1. Alkol — En Güçlü Tahmin Edici**
- Yüksek alkol içeriği, daha iyi kalite ile güçlü bir şekilde ilişkilidir.
- Kalite 8 şaraplar belirgin şekilde daha yüksek alkol seviyesi gösterir.
- Net yükseliş trendi: kalite ↑ → alkol ↑.

#### **2. Sülfatlar**
- Orta düzeyde pozitif korelasyon.
- Antioksidan ve antimikrobiyal ajan olarak işlev görür.
- İyi kaliteli şaraplarda biraz daha yüksektir.

#### **3. Sitrik Asit**
- Tazelik ve lezzet katar.
- Kalite ile hafif pozitif korelasyon.

---

### 🔽 3.2 Orta Etkili Özellikler (Negatif Korelasyon)
#### **4. Uçucu Asitlik — Güçlü Negatif Etki**
- Yüksek değerler sirke benzeri tada neden olur.
- Kalitenin en güçlü düşürücülerinden biri.

#### **5. Yoğunluk**
- Hafif negatif korelasyon.
- Alkol ve şeker seviyesi ile ilişkilidir.

---

### ➖ 3.3 Düşük Etkili Özellikler (Minimal Korelasyon)
- **Sabit Asitlik:** Zayıf korelasyon
- **Artık Şeker:** Çok zayıf etki (Vinho Verde tipik olarak kuru olur)
- **Klorürler:** Minimal etki
- **Serbest Sülfür Dioksit:** Zayıf
- **Toplam Sülfür Dioksit:** Sınırlı etki
- **pH:** Çok zayıf korelasyon (yaygın aralık 3.0–3.5)

---

## 📈 4. İstatistiksel İçgörüler

### Korelasyon Öne Çıkanlar
#### **En Güçlü Pozitif Korelasyonlar**
- Sabit asitlik ↔ Sitrik asit (0.7)
- Sabit asitlik ↔ Yoğunluk (0.7)
- Serbest SO₂ ↔ Toplam SO₂ (0.7)

#### **En Güçlü Negatif Korelasyonlar**
- Sabit asitlik ↔ pH (-0.7)
- Alkol ↔ Yoğunluk (-0.5)
- Sitrik asit ↔ Uçucu asitlik (-0.6)

### Kalite ile Korelasyon
- **Pozitif:** Alkol (+0.48), Sülfatlar (+0.25), Sitrik asit (+0.23)
- **Negatif:** Uçucu asitlik (-0.39), Yoğunluk (-0.17)

---

## 📝 5. Sonuçlar ve Öneriler

### ✔ Şarap Kalitesi Tahmini İçin
1. **En Önemli Tahmin Ediciler:** Alkol ve uçucu asitlik
2. **İkincil Özellikler:** Sülfatlar, sitrik asit
3. **Düşük Önem:** pH, klorürler, şeker içeriği

### ✔ Şarap Üretimi İçin
1. Alkol içeriğini artırmak için fermantasyonu geliştirin
2. Hoş olmayan tatlardan kaçınmak için uçucu asitliği minimize edin
3. Sülfat ve sitrik asit seviyelerini izleyin
4. Stabil pH ve sülfür dioksit seviyelerini koruyun

### ✔ Veri Kalitesi Notları
- Eksik değer yok ✓
- Yinelenen girişler kaldırılmalı
- Dengesiz kalite dağılımı (3 ve 8 için az örnek)
- Gelecekteki veri setleri daha fazla uç kalite örneği içermeli

---

## 📉 6. Görselleştirme Özeti
Analiz sırasında aşağıdaki görselleştirmeler kullanılmıştır:

- Dağılım grafikleri (histogramlar, KDE)
- Kutu grafikleri (kaliteye göre alkol, kaliteye göre asitlik)
- Serpilme grafikleri
- Korelasyon ısı haritası
- Çiftli ilişkiler

Bu grafikler, kalite seviyeleri arasında alkol, uçucu asitlik ve sülfatlarda anlamlı farklılıkları vurgulamıştır.

## 📊 Örnek Görselleştirmeler

### Şarap Kalitesi Dağılımı
<img src="plots/quality_frequency_sorted.png" width="450">

### Kaliteye Göre Alkol
<img src="plots/alcohol_by_quality_boxplot.png" width="450">

### Korelasyon Isı Haritası
<img src="plots/correlation_heatmap.png" width="450">

### Kaliteye Göre Yoğunluk
<img src="plots/density_by_quality_boxplot.png" width="450">

### Uçucu Asitlik Dağılımı
<img src="plots/volatile_acidity_histogram.png" width="450">

### Kimyasal Elementlerin Kalite Üzerindeki Etkisi
<img src="plots/chemical_elements_impact.png" width="450">

---

## 🛠️ Kullanılan Teknolojiler
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
