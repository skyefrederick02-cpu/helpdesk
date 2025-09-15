from django.test import TestCase
from django.urls import reverse
from .models import Ticket


class TicketViewsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Create a ticket for testing
        cls.ticket = Ticket.objects.create(
            title="Test Ticket", description="This is a test ticket."
        )

    def test_ticket_list_view(self):
        response = self.client.get(reverse("tickets:ticket_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Ticket")
        self.assertTemplateUsed(response, "tickets/ticket_list.html")

    def test_ticket_detail_view(self):
        response = self.client.get(reverse("tickets:ticket_detail", args=[self.ticket.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Ticket")
        self.assertTemplateUsed(response, "tickets/ticket_detail.html")
