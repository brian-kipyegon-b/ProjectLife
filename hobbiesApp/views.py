from django.shortcuts import render

# Create your views here.
def landing(request):
    context = {'WelcomeMessage': 'Welcome to the Landing Page!!'}
    return render(request, 'hobbiesApp/landing.html')

def home(request):
    context = {'WelcomeMessage': 'Welcome to the Home Page!!'}
    return render(request, 'hobbiesApp/home.html', context)

def about(request):
    context = {'WelcomeMessage': "Welcome to the about page!!"}   
    return render(request, 'hobbiesApp/about.html', context) 

def contact(request):
    context = {'WelcomeMessage': 'Welcome to the Contact Page!!'} 
    return render(request, 'hobbiesApp/contact.html', context)
 