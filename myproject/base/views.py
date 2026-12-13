from django.shortcuts import render,redirect
from .models import Product,CartModel
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    print(request.method) #GET
    print(request.GET) #<QueryDict: {}> <QueryDict: {'q': ['dell']}>
    if request.user.is_authenticated:
        cartproduct_count = CartModel.objects.filter(host = request.user).count()
    else:
        cartproduct_count = False
    no_match = False
    trending = False
    offer = False
    if 'q' in request.GET:
        q = request.GET['q']
        all_products = Product.objects.filter(Q(pname__icontains = q) | Q(pdesc__icontains = q)) #searching results
        print(len(all_products))#<QuerySet []>
        if len(all_products)==0:
            no_match = True
    elif 'cat' in request.GET:
        cat = request.GET['cat']
        all_products = Product.objects.filter(pcategory = cat)
    elif 'trending' in request.GET:
        all_products = Product.objects.filter(trending = True)
        trending = True
    elif 'offer' in request.GET:
        all_products = Product.objects.filter(offer = True) 
        offer = True
    else:
        all_products = Product.objects.all()

    category = []
    a = Product.objects.all()
    for i in a: 
        if i.pcategory not in category:
            category+=[i.pcategory]
        print(category)
    return render(request,'home.html',{'all_products':all_products,'no_match':no_match,'category':category,'search_bar':True,'cartproduct_count':cartproduct_count,'trending':trending,'offer':offer})

@login_required(login_url='login_')
def addtocart(request,id):
    product = Product.objects.get(id=id)
    try:
        cp = CartModel.objects.get(pname = product.pname)
        cp.quantity+=1
        cp.totalprice+=product.price
        cp.save()
        print(cp)
    except:
        CartModel.objects.create(
            pname = product.pname,
            price = product.price,
            pcategory = product.pcategory,
            quantity = 1,
            totalprice = product.price,
            host = request.user
        )
    return redirect('home')

def cart(request):
    cartproduct_count = CartModel.objects.filter(host=request.user).count()
    print(cartproduct_count)
    cartproduct = CartModel.objects.filter(host=request.user)
    print(cartproduct)
    TA = 0
    for i in cartproduct:
        TA+=i.totalprice
    print(TA)
    
    return render(request,'cart.html',{'cartproduct':cartproduct,'TA':TA,'cartproduct_count':cartproduct_count})

def remove(request,id):
    cartproduct = CartModel.objects.get(id=id)
    cartproduct.delete()
    return redirect('cart')

def increment(request,id):
    cproduct = CartModel.objects.get(id=id)
    cproduct.quantity+=1
    cproduct.totalprice+=cproduct.price
    cproduct.save()
    return redirect('cart')

def decrement(request,id):
    cproduct = CartModel.objects.get(id=id)
    if cproduct.quantity>1:
        cproduct.quantity-=1
        cproduct.totalprice-=cproduct.price
        cproduct.save()
    else:
        cproduct.delete()
    return redirect('cart')

@login_required(login_url='login_')
def checkout(request):
    cartproduct = CartModel.objects.filter(host=request.user)
    TA = 0
    for i in cartproduct:
        TA += i.totalprice
    return render(request, 'checkout.html', {'cartproduct': cartproduct, 'TA': TA, 'cartproduct_count': cartproduct.count()})
@login_required(login_url='login_')
def buynow(request, id):
    product = Product.objects.get(id=id)
    try:
        CartModel.objects.get(pname=product.pname, host=request.user)
    except CartModel.DoesNotExist:
        CartModel.objects.create(
            pname=product.pname,
            price=product.price,
            pcategory=product.pcategory,
            quantity=1,
            totalprice=product.price,
            host=request.user
        )
    return redirect('checkout')


@login_required(login_url='login_')
def checkout(request):
    cartproduct = CartModel.objects.filter(host=request.user)
    TA = 0
    for i in cartproduct:
        TA += i.totalprice
    return render(request, 'checkout.html', {'cartproduct': cartproduct, 'TA': TA, 'cartproduct_count': cartproduct.count()})


@login_required(login_url='login_')
def placeorder(request):
    if request.method != 'POST':
        return redirect('checkout')
    cartproduct = list(CartModel.objects.filter(host=request.user))
    if not cartproduct:
        return redirect('cart')
    TA = 0
    for i in cartproduct:
        TA += i.totalprice
    CartModel.objects.filter(host=request.user).delete()  # empty the cart after ordering
    return render(request, 'ordersuccess.html', {'ordered': cartproduct, 'TA': TA, 'cartproduct_count': 0})
