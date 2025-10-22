from django.shortcuts import render, redirect,get_object_or_404
from .models import Product
from .forms import ContactForm

# Create your views here.

def home(request):
    return render(request, 'core/home.html')

def shop(request):
    return render(request, 'core/shop.html')

def cart(request):
    return render(request, 'core/cart.html')

def about(request):
    return render(request, 'core/about.html')




def shop(request):
    products = Product.objects.all()  
    return render(request, 'core/shop.html', {'products': products})




def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    # dacă produsul există deja în coș, creștem cantitatea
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



def increase_quantity(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        cart[str(product_id)] += 1
    request.session['cart'] = cart
    return redirect('cart')


def decrease_quantity(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        cart[str(product_id)] -= 1
        if cart[str(product_id)] <= 0:
            del cart[str(product_id)]
    request.session['cart'] = cart
    return redirect('cart')



def cart(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        product.quantity = quantity
        product.total_price = product.price * quantity
        total += product.total_price
        products.append(product)

    return render(request, 'core/cart.html', {'products': products, 'total': total})


def checkout(request):
    request.session['cart'] = {}  # golește coșul
    return render(request, 'core/checkout.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  
            return render(request, 'core/contact_success.html')
    else:
        form = ContactForm()

    return render(request, 'core/contact.html', {'form': form})


