from django.urls import path
from . import views

urlpatterns = [
    path('', views.public_login, name='public_login'),
    path('dashboard/', views.public_dashboard, name='public_dashboard'),
    path('submit/', views.submit_fir, name='submit_fir'),
    path('police/', views.police_dashboard, name='police_dashboard'),
    path('assign/<int:case_id>/', views.assign_case, name='assign_case'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('success/', views.success, name='success'),
    path('police-login/', views.police_login, name='police_login'),  # fixed double slash
]