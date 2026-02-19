from django.shortcuts import render

from django.shortcuts import render
from datetime import date

def home(request):
    context={
        'isim': 'Nuri',
        'soyisim': 'Tiras',
        'yas': 50,
         "dersler": ["Matematik", "Fen", "Bilişim"],
    }
    return render(request, 'index.html', context)

def imsakiye_view(request):
    # Örnek veri seti (Gerçek projede bunlar veritabanından gelebilir)
    gunler = [
        {'gun': 1, 'tarih': '19 Şubat', 'imsak': '05:51', 'iftar': '18:23', 'dua': 'Allahım senin rızan için oruç tuttum.'},
        {'gun': 2, 'tarih': '20 Şubat', 'imsak': '05:50', 'iftar': '18:24', 'dua': 'Ramazan berekettir, paylaşmaktır.'},
        {'gun': 3, 'tarih': '21 Şubat', 'imsak': '05:49', 'iftar': '18:25', 'dua': 'Oruç, nefsi terbiye eder.'},
        {'gun': 4, 'tarih': '22 Şubat', 'imsak': '05:48', 'iftar': '18:26', 'dua': 'Allahım, oruç tuttuğum için seni şükür ederim.'},
        {'gun': 5, 'tarih': '23 Şubat', 'imsak': '05:47', 'iftar': '18:27', 'dua': 'Ramazanın bereketini hissetmek için dua ediyorum.'},
        {'gun': 6, 'tarih': '24 Şubat', 'imsak': '05:46', 'iftar': '18:28', 'dua': 'Ramazanın bereketini hissetmek için dua ediyorum.'},
        {'gun': 7, 'tarih': '25 Şubat', 'imsak': '05:45', 'iftar': '18:29', 'dua': 'Allahım, oruç tuttuğum için seni şükür ederim.'},
        {'gun': 8, 'tarih': '26 Şubat', 'imsak': '05:44', 'iftar': '18:30', 'dua': 'Ramazanın bereketini hissetmek için dua ediyorum.'},
    ]
    
    context = {
        'imsakiye': gunler,
        'bugun': "19 Şubat 2026",
        'mesaj': "Hayırlı Ramazanlar!"
    }

    return render(request, 'gunler.html', context)