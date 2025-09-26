from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    View,
)
from django.shortcuts import render
from .models import Ticket
from django.db.models import Count, Case, When


class StatsView(View):
    def get(self, request, *args, **kwargs):
        stats = Ticket.objects.aggregate(
            total_tickets=Count('id'),
            open_tickets=Count(Case(When(status='open', then=1))),
            in_progress_tickets=Count(Case(When(status='in_progress', then=1))),
            closed_tickets=Count(Case(When(status='closed', then=1))),
        )
        return render(request, 'tickets/stats.html', {'stats': stats})


class TicketListView(ListView):
    model = Ticket
    template_name = 'tickets/ticket_list.html'
    context_object_name = 'tickets'

class TicketDetailView(DetailView):
    model = Ticket
    template_name = 'tickets/ticket_detail.html'

class TicketCreateView(CreateView):
    model = Ticket
    template_name = 'tickets/ticket_form.html'
    fields = ['title', 'description', 'status']

    def get_success_url(self):
        return reverse_lazy('ticket_list')

class TicketUpdateView(UpdateView):
    model = Ticket
    template_name = 'tickets/ticket_form.html'
    fields = ['title', 'description', 'status']

    def get_success_url(self):
        return reverse_lazy('ticket_list')

class TicketDeleteView(DeleteView):
    model = Ticket
    template_name = 'tickets/ticket_confirm_delete.html'
    success_url = reverse_lazy('ticket_list')