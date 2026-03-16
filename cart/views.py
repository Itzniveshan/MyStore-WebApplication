from django.shortcuts import render

# Create your views here.
# cart/views.py

from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product

def cart_view(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())

    cart_items = []
    total = 0

    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'cart/cart.html', {
        'cart_items': cart_items,
        'total': total
    })


def add_to_cart(request, product_id):

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1

    request.session['cart'] = cart

    return redirect('cart')


def remove_from_cart(request, product_id):

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]

    request.session['cart'] = cart

    return redirect('cart')

def remove_from_cart(request, product_id):

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]

    request.session['cart'] = cart

    return redirect('cart')


def decrease_cart(request, product_id):

    cart = request.session.get('cart', {})

    if str(product_id) in cart:

        if cart[str(product_id)] > 1:
            cart[str(product_id)] -= 1
        else:
            del cart[str(product_id)]

    request.session['cart'] = cart

    return redirect('cart')

def checkout(request):

    if request.method == "POST":

        request.session['cart'] = {}

        return render(request,'cart/success.html')

    return render(request,'cart/checkout.html')