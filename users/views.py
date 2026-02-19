from django.shortcuts import render

def home(request):
    context={
        'isim': 'Nuri',
        'soyisim': 'Tiras',
        'yas': 50,
         "dersler": ["Matematik", "Fen", "Bilişim"],
    }
    return render(request, 'index.html', context)
