import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# 1. Tarayıcı Konfigürasyonu
chrome_options = Options()
chrome_options.add_argument(
    "--headless"
)  # Tarayıcı penceresinin arka planda görünmeden çalışmasını sağlar
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

# WebDriver Otomatik Kurulumu ve Başlatılması
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()), options=chrome_options
)

# Hedef dinamik web sitesi
hedef_url = "https://quotes.toscrape.com/js/"
driver.get(hedef_url)
time.sleep(3)  # İlk yüklemede JavaScript elementlerinin oturması için bekleme süresi

kazinan_veriler = []
sayfa_numarasi = 1
maksimum_sayfa = 3  # Test amaçlı ilk 3 sayfa ile sınırlandırılmıştır

print("=" * 50)
print("[BAŞLANGIÇ] Dinamik Veri Kazıma İşlemi Başladı...")
print("=" * 50)

while sayfa_numarasi <= maksimum_sayfa:
    print(f"[TARAMA] Sayfa {sayfa_numarasi} inceleniyor...")

    # Dinamik olarak yüklenen ana eleman bloklarını yakalama
    quote_elementleri = driver.find_elements(By.CLASS_NAME, "quote")

    for element in quote_elementleri:
        try:
            metin = element.find_element(By.CLASS_NAME, "text").text
            yazar = element.find_element(By.CLASS_NAME, "author").text

            # Etiketleri liste halinde alıp virgülle ayrılmış metne dönüştürme
            etiket_elementleri = element.find_elements(By.CLASS_NAME, "tag")
            etiketler = ", ".join([tag.text for tag in etiket_elementleri])

            kazinan_veriler.append(
                {"Alinti": metin, "Yazar": yazar, "Etiketler": etiketler}
            )
        except Exception as e:
            print(f"[HATA] Element ayıklanırken sorun oluştu: {str(e)}")
            continue

    # Sayfalama (Pagination) Kontrolü ve Dinamik Tıklama İşlemi
    try:
        # Sonraki sayfa (Next) butonunu CSS Selector ile tespit etme
        sonraki_butonu = driver.find_element(By.CSS_SELECTOR, "li.next a")
        sonraki_butonu.click()

        # Sayfa geçişi sonrası dinamik içeriğin yüklenmesi için güvenli bekleme süresi
        time.sleep(2)
        sayfa_numarasi += 1
    except:
        # 'Next' butonu bulunamazsa son sayfaya gelinmiş demektir, döngü sonlanır
        print("[BİLGİ] Sonraki sayfa butonu bulunamadı veya son sayfaya ulaşıldı.")
        break

# Tarayıcı oturumunu güvenli bir şekilde kapatma
driver.quit()

# 2. Elde Edilen Verileri Excel Formatına Dönüştürme
if kazinan_veriler:
    df = pd.DataFrame(kazinan_veriler)
    cikti_dosyasi = "dinamik_web_verileri.xlsx"

    # Excel formatında çıktı alma (openpyxl motoru kullanılır)
    df.to_excel(cikti_dosyasi, index=False, engine="openpyxl")

    print("=" * 50)
    print(f"[BAŞARILI] İşlem tamamlandı.")
    print(f"[SONUÇ] Toplam {len(df)} adet satır veri çekildi.")
    print(f"[DOSYA] Veriler '{cikti_dosyasi}' adıyla diske kaydedildi.")
    print("=" * 50)
else:
    print("[HATA] Herhangi bir veri kazınamadı. Sitenin yapısını veya bağlantınızı kontrol edin.")