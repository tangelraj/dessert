from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('aboutus/', views.aboutus, name='aboutus'),
    path('all/', views.all_desserts, name='all'),
    path('blog/', views.blog, name='blog'),
    path('browni/', views.browni, name='browni'),
    path('contact/', views.contact, name='contact'),
    path('cup/', views.cup, name='cup'),
    path('faq/', views.faq, name='faq'),
    path('jar/', views.jar, name='jar'),
    path('order/', views.order, name='order'),
    path('pastry/', views.pastry, name='pastry'),
    path('policy/', views.policy, name='policy'),
    path('refund/', views.refund, name='refund'),
    path('tarts/', views.tarts, name='tarts'),
    path('tea/', views.tea, name='tea'),
    path('terms/', views.terms, name='terms'),
]
