from django.shortcuts import render
import random

def home(request):
    context={
        'isim': 'Nuri',
        'soyisim': 'Tiras',
        'yas': 50,
         "dersler": ["Matematik", "Fen", "Bilişim"],
    }
    return render(request, 'index.html', context)

def ramazan_anasayfa(request):
    # Günün içeriği için basit bir liste
    ayetler = [
        "Ey iman edenler! Allah’a karşı gelmekten sakınmanız için oruç, sizden öncekilere farz kılındığı gibi size de farz kılındı. (Bakara, 183)",
        "Ramazan ayı, insanlara yol gösterici, doğrunun ve doğruyu eğriden ayırmanın açık delilleri olarak Kur’an’ın indirildiği aydır. (Bakara, 185)",
        "Ye, iç, gözün aydın olsun! İnsanlardan birini görecek olursan: «Ben Rahmân’a susma orucu adamıştım. O bakımdan bugün hiç kimseyle konuşmayacağım» diye işaret et. (Meryem, 26)",

    ]

    # İftar vakitleri (Örnek veri)
    imsakiye = [
        {'gun': '1. Gün', 'sehir': 'Kahramanmaraş', 'iftar': '18:23', 'sahur': '05:51'},
        {'gun': '2. Gün', 'sehir': 'Kahramanmaraş', 'iftar': '18:24', 'sahur': '05:50'},
        {'gun': '3. Gün', 'sehir': 'Kahramanmaraş', 'iftar': '18:25', 'sahur': '05:49'},   
    ]

    context = {
        'gunun_ayeti': random.choice(ayetler),
        'imsakiye_listesi': imsakiye,
        'baslik': 'Hayırlı Ramazanlar'
    }
    
    return render(request, 'ramazan.html', context)