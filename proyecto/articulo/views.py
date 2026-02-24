from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Articulo
from .forms import ArticuloForm

class ArticuloListView(ListView):
    model = Articulo
    template_name = 'articulo/articulo_list.html'
    context_object_name = 'articulos'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(nombre__icontains=q)
        return queryset

class ArticuloCreateView(CreateView):
    model = Articulo
    form_class = ArticuloForm
    template_name = 'articulo/articulo_form.html'
    success_url = reverse_lazy('articulo:list')

class ArticuloUpdateView(UpdateView):
    model = Articulo
    form_class = ArticuloForm
    template_name = 'articulo/articulo_form.html'
    success_url = reverse_lazy('articulo:list')

class ArticuloDeleteView(DeleteView):
    model = Articulo
    template_name = 'articulo/articulo_confirm_delete.html'
    success_url = reverse_lazy('articulo:list')