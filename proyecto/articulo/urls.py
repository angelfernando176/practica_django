from django.urls import path
from . import views

app_name = 'articulo'

urlpatterns = [
    path('', views.ArticuloListView.as_view(), name='list'),
    path('nuevo/', views.ArticuloCreateView.as_view(), name='create'),
    path('<int:pk>/editar/', views.ArticuloUpdateView.as_view(), name='update'),
    path('<int:pk>/eliminar/', views.ArticuloDeleteView.as_view(), name='delete'),
]