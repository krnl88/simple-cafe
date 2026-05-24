from django.shortcuts import get_object_or_404, redirect, render
from .models import MenuItem


def home(request):
    featured_items = MenuItem.objects.filter(is_available=True)[:3]

    return render(request, 'cafe/home.html', {
        'featured_items': featured_items
    })


def menu(request):
    cakes_items = MenuItem.objects.filter(category='cakes')
    drinks_items = MenuItem.objects.filter(category='drinks')

    return render(request, 'cafe/menu.html', {
        'cakes_items': cakes_items,
        'drinks_items': drinks_items
    })



def add_to_order(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)

    cart = request.session.get("cart", {})

    item_id_string = str(item.id)

    if item_id_string in cart:
        cart[item_id_string] += 1
    else:
        cart[item_id_string] = 1

    request.session["cart"] = cart

    return redirect("menu")
    

def delete_from_order(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)

    cart = request.session.get("cart", {})

    item_id_string = str(item.id)
    
    a = cart.pop(item_id_string, None)

    request.session["cart"] = cart

    return redirect("menu")


def order(request):
    cart = request.session.get("cart", {})

    order_items = []
    total_price = 0

    for item_id, quantity in cart.items():
        menu_item = get_object_or_404(MenuItem, id=item_id)
        subtotal = menu_item.price * quantity
        total_price += subtotal

        order_items.append({
            "menu_item": menu_item,
            "quantity": quantity,
        })

    return render(request, "cafe/order.html", {
        "order_items": order_items,
        "total_price": total_price,
    })

def contact(request):
    return render(request, 'cafe/contact.html')