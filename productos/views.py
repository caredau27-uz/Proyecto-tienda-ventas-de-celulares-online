from django.shortcuts import render
from .models import Producto

def inicio(request):
    return render(request, 'productos/inicio.html')

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'productos/lista.html', {'productos': productos})
