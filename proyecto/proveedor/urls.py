from django.urls import path
from . import views

app_name = 'proveedor'

urlpatterns = [
    path('', views.ProveedorListView.as_view(), name='list'),
    path('nuevo/', views.ProveedorCreateView.as_view(), name='create'),
    path('<int:pk>/editar/', views.ProveedorUpdateView.as_view(), name='update'),
    path('<int:pk>/eliminar/', views.ProveedorDeleteView.as_view(), name='delete'),
]