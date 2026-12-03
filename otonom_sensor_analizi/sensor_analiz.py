import pandas as pd
import numpy as np


# En az bir fonksiyon şartı için: En yakın engele göre güvenlik durumu belirleyen fonksiyon
def guvenlik_durumu_belirle(en_yakin_mesafe: float) -> str:
    if en_yakin_mesafe < 5.0:
        return "KRİTİK TEHLİKE! Acil frenleme gerekiyor."
    elif en_yakin_mesafe < 15.0:
        return "DİKKAT! Engel yaklaşıyor, hızı düşür."
    else:
        return "GÜVENLİ. Yol açık."


# En az bir class şartı için: Sensör verilerini işleyen sınıf
class OtonomSensorAnalizcisi:
    def __init__(self, dosya_yolu: str):
        self.dosya_yolu = dosya_yolu
        self.veri = None

    def veriyi_oku(self):
        """Pandas kullanarak CSV dosyasını okur."""
        self.veri = pd.read_csv(self.dosya_yolu)
        print(f"'{self.dosya_yolu}' başarıyla okundu. Toplam {len(self.veri)} kayıt var.\n")

    def analiz_et(self):
        """NumPy kullanarak ortalama hız, ortalama mesafe ve en yakın engeli hesaplar."""
        if self.veri is None:
            print("Hata: Önce veriyi_oku() metodunu çalıştırmalısınız!")
            return

        # Pandas sütunlarını NumPy dizilerine (array) çeviriyoruz
        hizlar = np.array(self.veri["hiz_kmh"])
        mesafeler = np.array(self.veri["engel_mesafesi_m"])

        # NumPy hesaplamaları
        ortalama_hiz = np.mean(hizlar)
        ortalama_mesafe = np.mean(mesafeler)
        en_yakin_engel = np.min(mesafeler)
        maksimum_hiz = np.max(hizlar)

        # Fonksiyonumuzu çağırarak güvenlik durumunu alıyoruz
        durum = guvenlik_durumu_belirle(en_yakin_engel)

        # Sonuçları ekrana yazdırıyoruz
        print("--- OTONOM ARAÇ SENSÖR ANALİZ RAPORU ---")
        print(f"Ortalama Hız          : {ortalama_hiz:.2f} km/s")
        print(f"Maksimum Hız          : {maksimum_hiz:.2f} km/s")
        print(f"Ortalama Engel Mesafe : {ortalama_mesafe:.2f} metre")
        print(f"En Yakın Engel        : {en_yakin_engel:.2f} metre")
        print(f"Sistem Değerlendirmesi: {durum}")


# Ana program akışı
if __name__ == "__main__":
    analizci = OtonomSensorAnalizcisi("sensor_verileri.csv")
    analizci.veriyi_oku()
    analizci.analiz_et()