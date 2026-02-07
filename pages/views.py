from django.shortcuts import render, redirect

def home(request):
    return render(request, 'pages/index.html')

def about(request):
    return render(request, 'pages/about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        print(f"Received message from {name} ({email}): {message}")
        return redirect('home')
    return render(request, 'pages/contact.html')
