from django.shortcuts import render


def home(request):
    phone_id = [
        {'id': 1, 'name': 'vivo'},
        {'id': 2, 'name': 'samsung'},
    ]
    return render(request, 'home.html')
def contact(request):
    if request.POST:
        with open ('contact.txt', 'a') as f:
            f.write(f"{request.POST.get('name')}:  {request.POST.get('message').replace('\r', '')}")

    return render(request, 'contact.html')
def show(request, brand_id):
    return home(request)

phone_id = [
    {'id': 1, 'name':'vivo'},
    {'id': 2, 'name':'samsung'},
]