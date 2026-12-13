from django.urls import path
from .views import *

urlpatterns = [
    path('',home,name='home'), #home page
    path('addtocart/<int:id>',addtocart,name='addtocart'),
    path('cart/',cart,name='cart'), #cart page
    path('remove/<int:id>',remove,name='remove'),
    path('increment/<int:id>',increment,name='increment'),
    path('decrement/<int:id>',decrement,name='decrement'),
    path('checkout/', checkout, name='checkout'),
    path('placeorder/',placeorder,name='placeorder'),
]