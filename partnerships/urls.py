from django.urls import path
from . import views

app_name = 'partnerships'

urlpatterns = [
	path('', views.home, name='home'),
	path('colleges/', views.college_list, name='college-list'),
	path('programs/', views.program_list, name='program-list'),
	path('partners/', views.partner_list, name='partner-list'),
	path('partners/<int:pk>/', views.partner_detail, name='partner-detail'),
	path('partners/add/', views.partner_add, name='partner-add'),
	path('partners/<int:pk>/edit/', views.partner_edit, name='partner-edit'),
	path('partners/<int:pk>/delete/', views.partner_delete, name='partner-delete'),
]
