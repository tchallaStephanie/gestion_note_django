from django.http import HttpResponse 
from django.shortcuts import render

def jpl(request):
    
	return render(request,"notes/jpl.html")