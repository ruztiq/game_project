from django.urls import path
from . import views
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('rechtliches/', views.info_page, name='info_page'),
    path('contract/<int:employee_id>/', views.generate_contract, name='generate_contract'),
]
