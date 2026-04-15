from django.urls import path
from . import views

urlpatterns = [
    path('', views.services_list, name='services-list'),
    path('create/', views.service_create, name='service-create'),
    path('<int:pk>/update/', views.service_update, name='service-update'),
    path('<int:pk>/delete/', views.service_delete, name='service-delete'),
]