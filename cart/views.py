from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .cart import Cart
from .models import Order, OrderItem
from product.models import Product
from menu.models import MenuItem
import json

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/cart.html', {
        'cart': cart,
        'cart_items': list(cart),
        'total': cart.get_total(),
    })

@require_POST
def cart_add(request):
    cart = Cart(request)
    data = json.loads(request.body)
    item_id = data.get('id')
    item_type = data.get('type', 'product')
    quantity = int(data.get('quantity', 1))

    if item_type == 'product':
        item = get_object_or_404(Product, pk=item_id, available=True)
        cart.add(item_id, item.title, item.price, quantity, 'product')
    elif item_type == 'menu':
        item = get_object_or_404(MenuItem, pk=item_id, available=True)
        cart.add(item_id, item.name, item.price, quantity, 'menu')

    return JsonResponse({
        'success': True,
        'count': cart.get_count(),
        'total': cart.get_total(),
        'message': f'Đã thêm vào giỏ hàng!'
    })

@require_POST
def cart_update(request):
    cart = Cart(request)
    data = json.loads(request.body)
    key = data.get('key')
    quantity = int(data.get('quantity', 1))
    cart.update(key, quantity)

    item_subtotal = 0
    for i in cart:
        if i['key'] == key:
            item_subtotal = i['subtotal']
            break

    return JsonResponse({
        'success': True,
        'count': cart.get_count(),
        'total': cart.get_total(),
        'item_subtotal': item_subtotal,
    })

@require_POST
def cart_remove(request):
    cart = Cart(request)
    data = json.loads(request.body)
    key = data.get('key')
    cart.remove(key)
    return JsonResponse({
        'success': True,
        'count': cart.get_count(),
        'total': cart.get_total(),
    })

def cart_count(request):
    cart = Cart(request)
    return JsonResponse({'count': cart.get_count()})

def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, 'Giỏ hàng của bạn đang trống!')
        return redirect('cart:detail')

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        note = request.POST.get('note', '').strip()

        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            session_key=request.session.session_key or '',
            customer_name=name,
            customer_email=email,
            customer_phone=phone,
            customer_address=address,
            note=note,
            total_price=cart.get_total(),
        )

        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=Product.objects.filter(pk=item['id']).first() if item['type'] == 'product' else None,
                menu_item=MenuItem.objects.filter(pk=item['id']).first() if item['type'] == 'menu' else None,
                name=item['name'],
                price=item['price'],
                quantity=item['quantity'],
            )

        cart.clear()
        return redirect('cart:order_success', pk=order.pk)

    # Gợi ý điền sẵn thông tin nếu người dùng đã đăng nhập
    initial = {'name': '', 'email': '', 'phone': '', 'address': ''}
    if request.user.is_authenticated:
        initial['name'] = request.user.get_full_name() or request.user.username
        initial['email'] = request.user.email
        profile = getattr(request.user, 'profile', None)
        if profile:
            initial['phone'] = profile.phone
            initial['address'] = profile.address

    return render(request, 'cart/checkout.html', {
        'cart': cart,
        'cart_items': list(cart),
        'total': cart.get_total(),
        'initial': initial,
    })


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items').order_by('-created_at')
    return render(request, 'cart/order_history.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if order.user_id != request.user.id:
        return HttpResponseForbidden('Bạn không có quyền xem đơn hàng này.')
    return render(request, 'cart/order_detail.html', {'order': order})

def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'cart/order_success.html', {'order': order})
