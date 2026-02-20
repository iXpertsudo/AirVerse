from django.shortcuts import render

# Create your views here.
def index (request):
    return render(request,'index.html')

def aircraft (request):
    return render(request, 'aircraft.html')
