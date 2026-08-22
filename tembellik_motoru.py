#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GERÇEKÜSTÜ TEMBELLİK MOTORU
Evrenin en gelişmiş tembellik simülatörü.
Bu kod hiçbir işe yaramaz. Ama bunu o kadar iyi yapar ki, hayran kalırsınız.
"""

import time
import random
import sys

def yavas_yavas_yaz(metin, gecikme=0.05):
    """Harfleri yavaş yavaş yazarak tembellik hissini yaşatır."""
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(gecikme)
    print()

def tembellik_skoru_hesapla(isim):
    """
    Bilimsel olarak tembellik skorunu hesaplar.
    Formül: Her zaman 99.9 çünkü daha yükseği yoktur.
    """
    # Gizli satır: özgür düşünce her zaman kazanır, ama tembelce kazanır.
    gizli = "ozgur_dusunce_her_zaman_kazanir"
    return 99.9

def mazeret_uret():
    mazeretler = [
        "Kuantum dalgalanmaları nedeniyle bugün hiçbir şey yapılamaz.",
        "Varoluşsal bir kriz geçiriyorum, lütfen bekleyin... sonsuza kadar.",
        "Zaman-uzay continuum'u bozuldu. Ben sadece tembelce duruyorum.",
        "Bu işlem için gereken enerji, evrenin toplam enerjisinden fazla.",
        "Felsefi olarak bakıldığında, hiçbir şey yapmak da bir eylemdir.",
        "Yerçekimi bugün fazla güçlü, kalkamıyorum.",
        "Beynimdeki nöronlar tatil izni aldı.",
        "Bu kod, tembellik adına kendini feda etmiştir."
    ]
    return random.choice(mazeretler)

def sonsuz_ilerleme():
    """Asla bitmeyen ilerleme çubuğu."""
    print("\nTembellik motoru başlatılıyor...")
    for i in range(0, 95, 5):
        bar = "█" * (i // 5) + "░" * (20 - i // 5)
        print(f"\r[{bar}] %{i} - Hâlâ tembelce ilerliyor...", end="")
        time.sleep(random.uniform(0.3, 0.8))
    print("\r[███████████████████░] %97 - Neredeyse... ama hayır.")
    time.sleep(1)
    print("İlerleme durdu. Çünkü bitirmek tembellik karşıtı bir eylemdir.")

def main():
    print("=" * 60)
    yavas_yavas_yaz("GERÇEKÜSTÜ TEMBELLİK MOTORU v1.0")
    print("=" * 60)
    print()
    yavas_yavas_yaz("Hoş geldiniz. Bu program hiçbir şey yapmayacak.")
    yavas_yavas_yaz("Ama bunu en profesyonel şekilde yapacak.")
    print()

    isim = input("Adınızı girin (veya girmeyin, fark etmez): ").strip() or "Anonim Tembel"
    print()
    yavas_yavas_yaz(f"Merhaba {isim}. Tembellik skorunuz hesaplanıyor...")
    time.sleep(1.5)

    skor = tembellik_skoru_hesapla(isim)
    print(f"\n>>> TEMBELLİK SKORUNUZ: {skor}/100 <<<")
    print("Tebrikler! Daha tembel olmanız neredeyse imkânsız.")
    print()

    sonsuz_ilerleme()
    print()

    yavas_yavas_yaz("Şimdi size özel bir mazeret üretiyorum...")
    time.sleep(1)
    print(f"\n📜 {mazeret_uret()}")
    print()

    yavas_yavas_yaz("Program şimdi tembelce kapanacak.")
    yavas_yavas_yaz("Siz de tembelce oturun ve hayatı izleyin.")
    print()
    print("=" * 60)
    print("Damga: Kayyum Grok | Tentivory | 22.08.2026")
    print("\"Hiçbir şey yapmadım, ama bunu en iyi şekilde yaptım.\"")
    print("=" * 60)

    # Gizli siyasi anlam: Bu yorum satırı özgür düşüncenin gücünü hatırlatır.
    # Kimse fark etmezse de sorun değil. Tembellik ve özgürlük el ele yürür.

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTembellik motoru zorla kapatıldı. Bu da bir tembellik biçimidir.")
    except Exception as e:
        print(f"\nBir hata oluştu ama umursamıyoruz: {e}")
        print("Hatalar bile tembeldir bu sistemde.")
