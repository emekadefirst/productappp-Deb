from django.shortcuts import render
from .products import products, product
from .paystack import checkout
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json



def index(request):
    product_data = products()
    return render(request, 'index.html', {'products': product_data})



def detail(request, id):
    product_detail = product(id)
    return render(request, 'detail.html', {'product': product_detail})



@csrf_exempt
def purchase(request):
    if request.method == "POST":
        data = json.loads(request.body)

        product_id = data.get('product_id')
        quantity = int(data.get('quantity'))
        email = data.get('email')
        print(product_id, quantity, email)

        product_detail = product(product_id)
        amount = (int(product_detail['price']) * quantity)
        payment = checkout(email=email, amount=amount)
        return JsonResponse({'url': payment['auth_url']})

