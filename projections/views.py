
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.utils.dateparse import parse_date
from django.views.generic import (ListView, DetailView, CreateView, UpdateView, DeleteView)
from .forms import ProjectionForm
from .models import Projection, Salle

class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

class ProjectionListView(ListView):
    model = Projection
    template_name = 'projection_list.html'
    paginate_by = 10

    def get_queryset(self):
        qs = Projection.objects.select_related("film", "salle")
        q = self.request.GET.get("q","").strip()
        salle = self.request.GET.get("salle","")
        date = parse_date(self.request.GET.get("date",""))
        if q:
            qs = qs.filter(Q(film__titre__icontains=q)|
                           Q(salle__nom__icontains=q)|
                           Q(salle__lieu__icontains=q))
        if salle.isdigit():
            qs = qs.filter(salle__id=int(salle))
        if date:
            qs = qs.filter(date_debut__date = date)
        return qs
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["salles"] = Salle.objects.all()
        ctx["q"] = self.request.GET.get("q","")
        ctx["salle_sel"] = self.request.GET.get("salle","")
        ctx["date_sel"] = self.request.GET.get("date","")
        return ctx


class ProjectionDetailView(DetailView):
    model = Projection
    template_name = 'projection_detail.html'


class ProjectionCreateView(StaffRequiredMixin, SuccessMessageMixin, CreateView):
    model = Projection
    form_class = ProjectionForm
    template_name = 'projection_form.html'
    success_url = reverse_lazy('projections:liste')
    success_message = ("projections ajouté.")


class ProjectionUpdateView(StaffRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Projection
    form_class = ProjectionForm
    template_name = 'projection_form.html'
    success_url = reverse_lazy('projections:liste')
    success_message = "projections modifée."


class ProjectionDeleteView(StaffRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Projection
    template_name = 'projection_confirm_delete.html'
    success_url = reverse_lazy('projections:liste')

