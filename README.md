# Otonom Araç Sensör Verisi Analizi

Bu proje, Uludağ Üniversitesi Yapay Zeka Topluluğu (TALOS) 3. Hafta çalışmaları kapsamında geliştirilmiş bir Python veri analizi uygulamasıdır. Otonom bir araca ait hız ve engel mesafesi sensör verilerini okuyarak temel güvenlik analizleri gerçekleştirir.

## Proje Özellikleri
* **Veri Okuma:** `Pandas` kütüphanesi kullanılarak `.csv` formatındaki sensör kayıtları okunur.
* **Sayısal Analiz:** `NumPy` kütüphanesi ile aracın ortalama hızı, maksimum hızı, ortalama engel mesafesi ve en yakın engel mesafesi hesaplanır.
* **Nesne Yönelimli ve Fonksiyonel Yapı:** Veri işleme süreci `OtonomSensorAnalizcisi` sınıfı (`class`) üzerinden yönetilirken, güvenlik durumu değerlendirmesi bağımsız bir fonksiyon (`guvenlik_durumu_belirle`) ile yapılır.

## Dosya Yapısı
```text
otonom_sensor_analizi/
├── sensor_verileri.csv   # Zaman, hız ve engel mesafesi verilerini içeren örnek veri seti
├── sensor_analiz.py      # Veri okuma ve analiz kodlarını içeren ana Python dosyası
└── README.md             # Proje dokümantasyonu
