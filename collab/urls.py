from django.urls import path 
from . import views

urlpatterns = [
    # path('', views.base , name ='base'),
    path('dashboard/', views.dashboard , name ='dashboard'),
    # path('profile/', views.profile , name ='profile'),
    # path('contact/', views.contact , name ='contact'),
    #  path('delete_account/', views.delete_account, name='delete_account'),
     
]
