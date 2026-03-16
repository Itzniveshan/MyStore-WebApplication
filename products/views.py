from django.shortcuts import render

# Create your views here.
from .models import Product

from django.contrib.auth.decorators import login_required
from django.db.models import Q

@login_required(login_url='/accounts/login/')
def product_list(request):

    products = Product.objects.all()

    return render(request,'products/list.html',{'products':products})


def product_detail(request,slug):

    product = Product.objects.get(slug=slug)

    return render(request,'products/detail.html',{'product':product})

# def product_list(request):
#     query = request.GET.get('q')
    
#     if query:
#         products = Product.objects.filter(name__icontains=query)
#     else:
#         products = Product.objects.all()

#     return render(request, 'products/list.html', {'products': products})



from django.db.models import Q
from .models import Product

def product_list(request):

    query = request.GET.get('q')

    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(category__name__icontains=query)
        )
    else:
        products = Product.objects.all()

    return render(request, "products/list.html", {"products": products})