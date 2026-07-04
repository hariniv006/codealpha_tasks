from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from .models import Product, Category, Order, OrderItem
from .forms import RegistrationForm, CheckoutForm
from decimal import Decimal

def product_list(request):
    products = Product.objects.filter(stock__gt=0)  
    categories = Category.objects.all()
    
    
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    

    category_slug = request.GET.get('category')
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
    }
    return render(request, 'store/product_list.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'store/product_detail.html', {'product': product})

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('product_list')
    else:
        form = RegistrationForm()
    return render(request, 'store/register.html', {'form': form})

def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    
    cart_copy = cart.copy()
    for product_id_str, quantity in cart.items():
        try:
            product = Product.objects.get(id=int(product_id_str))

            if product.stock < quantity:
            
                cart_copy[product_id_str] = product.stock
                if product.stock == 0:
                    del cart_copy[product_id_str]
                messages.warning(request, f'{product.name} stock reduced to {product.stock} available.')
        except Product.DoesNotExist:
            
            if product_id_str in cart_copy:
                del cart_copy[product_id_str]
                messages.warning(request, 'A product in your cart is no longer available.')
    
    
    request.session['cart'] = cart_copy
    
    
    for product_id_str, quantity in cart_copy.items():
        product = get_object_or_404(Product, id=int(product_id_str))
        subtotal = product.price * quantity
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
            'max_stock': product.stock,  
        })
    
    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    
    
    product = get_object_or_404(Product, id=product_id)
    
    
    if product.stock <= 0:
        messages.error(request, f'Sorry, {product.name} is out of stock!')
        return redirect('product_list')
    
    
    current_quantity = cart.get(product_id_str, 0)
    if current_quantity >= product.stock:
        messages.error(request, f'Only {product.stock} units of {product.name} available!')
        return redirect('product_list')
    

    if product_id_str in cart:
        cart[product_id_str] += 1
    else:
        cart[product_id_str] = 1
    
    request.session['cart'] = cart
    
    
    product.stock -= 1
    product.save()
    
    messages.success(request, f'{product.name} added to cart! (Stock remaining: {product.stock})')
    return redirect('product_list')

def update_cart(request, product_id):
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 0))
        cart = request.session.get('cart', {})
        product_id_str = str(product_id)
        
        
        product = get_object_or_404(Product, id=product_id)
        
        
        current_quantity = cart.get(product_id_str, 0)
        
        if quantity > 0:
            
            available_stock = product.stock + current_quantity  
            
            if quantity > available_stock:
                messages.error(request, f'Only {available_stock} units available!')
                return redirect('cart_view')
            
            
            stock_difference = current_quantity - quantity
            if stock_difference > 0:
                
                product.stock += stock_difference
            else:
            
                product.stock -= abs(stock_difference)
            
            product.save()
            
            cart[product_id_str] = quantity
            messages.success(request, f'Cart updated! {product.name} quantity: {quantity}')
        else:
            
            if product_id_str in cart:
                product.stock += cart[product_id_str]
                product.save()
                del cart[product_id_str]
                messages.success(request, f'{product.name} removed from cart!')
        
        request.session['cart'] = cart
    
    return redirect('cart_view')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        
        product = get_object_or_404(Product, id=product_id)
        product.stock += cart[product_id_str]
        product.save()
        
        del cart[product_id_str]
        request.session['cart'] = cart
        messages.success(request, f'{product.name} removed from cart!')
    
    return redirect('cart_view')

@login_required
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, 'Your cart is empty!')
        return redirect('product_list')
    
    
    for product_id_str, quantity in cart.items():
        product = get_object_or_404(Product, id=int(product_id_str))
        if product.stock < quantity:
            messages.error(request, f'Not enough stock for {product.name}! Available: {product.stock}')
            return redirect('cart_view')
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            
            total = 0
            for product_id_str, quantity in cart.items():
                product = get_object_or_404(Product, id=int(product_id_str))
                total += product.price * quantity
            
            
            order = Order.objects.create(
                user=request.user,
                total_amount=total,
                shipping_address=form.cleaned_data['shipping_address'],
                phone=form.cleaned_data['phone']
            )
            
            
            for product_id_str, quantity in cart.items():
                product = get_object_or_404(Product, id=int(product_id_str))
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    price=product.price
                )
            
            
            request.session['cart'] = {}
            messages.success(request, f'Order #{order.id} placed successfully!')
            return redirect('order_confirmation', order_id=order.id)
    else:
        form = CheckoutForm()
    
    
    total = 0
    for product_id_str, quantity in cart.items():
        product = get_object_or_404(Product, id=int(product_id_str))
        total += product.price * quantity
    
    return render(request, 'store/checkout.html', {
        'form': form,
        'total': total
    })

@login_required
def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'store/order_confirmation.html', {'order': order})

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/order_history.html', {'orders': orders})

def custom_logout(request):
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, 'You have been successfully logged out!')
    return redirect('product_list')