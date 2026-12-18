from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView

from .models import Projeto
from .forms import ProjetoForm

'''def index(request):
    projetos = Projeto.objects.all()
    return render(request, "projetos/index.html", {"projetos": projetos})'''

class ProjetoListView(ListView):
    model = Projeto
    context_object_name = 'projetos'
    template_name = 'projetos/index.html'

'''def detalhe(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    return render(request, "projetos/projeto_detail.html", {"projeto": projeto})'''

class ProjetoDetailView(DetailView):
    model = Projeto
    context_object_name = 'projeto'
    template_name = 'projetos/projeto_detail.html'

class ProjetoCreateView(LoginRequiredMixin,CreateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'
    success_url = 'projetos:index'

    def form_valid(self):
        self.object.autor = self.request.user
        return super().form_valid()
    

class ProjetoUpdateView(UserPassesTestMixin,LoginRequiredMixin,UpdateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'
    success_url = 'projetos/index.html'

    def test_func(self):
        return self.object.autor == self.request.user

class ProjetoDeleteView(UserPassesTestMixin,DeleteView):
    model = Projeto
    template_name = 'projetos/excluir.html'
    success_url = 'projeto:index'

    def test_func(self):
        return self.object.autor == self.request.user