# Diyabet Tahmin Projesi

Bu proje, diyabet hastalığını tahmin etmek için makine öğrenimi modellerini kullanır.

## İçindekiler
1. [Giriş](#giriş)
2. [Veri Seti](#veri-seti)
3. [Veri Analizi](#veri-analizi)
4. [Model Eğitim](#model-eğitim)
5. [Performans Değerlendirme](#performans-değerlendirme)
6. [Kullanıcı Arayüzü](#kullanıcı-arayüzü)
7. [Sonuçlar ve Gelecek Çalışmalar](#sonuçlar-ve-gelecek-çalışmalar)
8. [Kullanım Kılavuzu](#kullanım-kılavuzu)
9. [Ekler](#ekler)

## Giriş
Bu proje, diyabet hastalığını tahmin etmek için çeşitli makine öğrenimi modelleri kullanmaktadır. Amaç, kullanıcının girdiği verilere dayanarak şeker hastası olup olmadığını belirlemektir...

## Veri Seti
Proje, `diabetes.csv` adlı veri setini kullanmaktadır. Bu veri seti, PIMA Indian Diyabet veri setidir ve aşağıdaki değişkenleri içermektedir:
- `Pregnancies`: Gebelik sayısı
- `Glucose`: Plazma glukoz konsantrasyonu
- `BloodPressure`: Diastolik kan basıncı (mm Hg)
- `SkinThickness`: Triseps deri kalınlığı (mm)
- `Insulin`: 2 saatlik serum insülini (mu U/ml)
- `BMI`: Vücut kitle indeksi (kg/m^2)
- `DiabetesPedigreeFunction`: Diyabet pedigree fonksiyonu
- `Age`: Yaş (yıl)
- `Outcome`: Hedef değişken (1: Şeker hastası, 0: Sağlıklı)

## Veri Analizi
Veri seti üzerinde gerçekleştirilen analizler ve görselleştirmeler:
- **Korelasyon Matrisi:**

![Korelasyon Matrisi](path/to/correlation_matrix.png)

## Model Eğitim
Bu projede kullanılan modeller ve bu modellerin teorik arka planı:

### Logistic Regression
Lojistik regresyon, iki sınıf arasındaki ayrımı modellemek için kullanılan istatistiksel bir yöntemdir...

## Performans Değerlendirme
Modellerin performanslarını değerlendirmek için kullanılan metrikler ve görseller:

### Karışıklık Matrisi:
![Karışıklık Matrisi](path/to/confusion_matrix.png)

### ROC Eğrisi:
![ROC Eğrisi](path/to/roc_curve.png)

## Kullanıcı Arayüzü
Kullanıcı arayüzü, tkinter kütüphanesi kullanılarak geliştirilmiştir...

## Sonuçlar ve Gelecek Çalışmalar
Bu projede elde edilen sonuçlar ve gelecekte yapılabilecek çalışmalar...

## Kullanım Kılavuzu
Projeyi çalıştırmak için gerekli adımlar:
1. Gerekli kütüphaneleri yükleyin:
    ```bash
    pip install -r requirements.txt
    ```
2. Proje dosyasını çalıştırın:
    ```bash
    python main.py
    ```


