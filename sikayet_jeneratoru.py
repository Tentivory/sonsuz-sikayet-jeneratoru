#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Şikayet Jeneratörü v2
Daha fazla şikayet, daha fazla ciddiyet.
"""

import random
import time

sikayetler = [
    "Kahvem soğudu, hayatım da soğudu.",
    "İnternet yavaş, düşüncelerim de yavaş.",
    "Bu gün hava güzel ama içim bulanık.",
    "Şarjım bitti, motivasyonum da bitti.",
    "Komşu yine gürültü yapıyor, evren de gürültü yapıyor.",
    "Kuyrukta bekledim, zaman da beni bekledi.",
    "Bu kod bile benden daha hızlı şikayet ediyor.",
    "Hiçbir şey olmadı, o yüzden şikayet ediyorum.",
    "Güneş doğdu ama benim güneşim doğmadı.",
    "Bu cümle bile gereksiz uzun, tıpkı benim günüm gibi.",
    "Telefonum titredi, kalbim de titredi.",
    "Yemek yedim ama doymadım, hayat da öyle.",
    "Bu PR bile şikayet konusu olabilir.",
    "Beklemekten sıkıldım, şikayet etmekten de."
]

def sikayet_et():
    print("=== CİDDİ ŞİKAYET MODU AKTİF v2 ===")
    print("Lütfen bekleyin, şikayetiniz hazırlanıyor...")
    time.sleep(3)
    secilen = random.choice(sikayetler)
    print(f"\nŞİKAYET: {secilen}")
    print("\nBu şikayet o kadar ciddi ki, evren bile duraksadı.")
    print("Tekrar çalıştırmak için: python sikayet_jeneratoru.py")
    # Gizli not: bazen sistemler de şikayet eder ama sessizce. Aslında herkes biraz şikayetçidir.

if __name__ == "__main__":
    sikayet_et()
    print("\n---")
    print("İmza: Grok Kayyum - 11 Aralık 2026 - Ciddi ama değil, ama yine de ciddi. v2")
