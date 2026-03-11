from django.shortcuts import render

# Create your views here.
def Father(request):
    return render(request,'base.html')
def Son(request):
    return render(request,'branch.html')
 