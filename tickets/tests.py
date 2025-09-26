from django.test import TestCase
from django.urls import reverse
from .models import Ticket

class TicketAppTests(TestCase):

    def setUp(self):
        """Создаем несколько тестовых заявок."""
        Ticket.objects.create(title="Тестовая заявка 1", description="Описание 1", status="open")
        Ticket.objects.create(title="Тестовая заявка 2", description="Описание 2", status="in_progress")
        Ticket.objects.create(title="Тестовая заявка 3", description="Описание 3", status="closed")

    def test_ticket_list_view(self):
        """Тест: страница списка заявок доступна и использует правильный шаблон."""
        response = self.client.get(reverse('ticket_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tickets/ticket_list.html')
        self.assertContains(response, 'Тестовая заявка 1') # Проверяем наличие заявки в списке

    def test_ticket_detail_view(self):
        """Тест: страница деталей заявки доступна."""
        ticket = Ticket.objects.get(title="Тестовая заявка 1")
        response = self.client.get(reverse('ticket_detail', args=[ticket.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tickets/ticket_detail.html')
        self.assertContains(response, ticket.title)

    def test_ticket_create_view(self):
        """Тест: можно создать новую заявку."""
        response = self.client.post(reverse('ticket_create'), {
            'title': 'Новая тестовая заявка',
            'description': 'Очень важное описание',
            'status': 'open'
        })
        # После создания должно перенаправить на список заявок
        self.assertRedirects(response, reverse('ticket_list'))
        # Проверяем, что заявка действительно создалась
        self.assertTrue(Ticket.objects.filter(title='Новая тестовая заявка').exists())

    def test_stats_view(self):
        """Тест: страница статистики доступна и отображает корректные данные."""
        response = self.client.get(reverse('stats'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tickets/stats.html')
        # Проверяем, что в контексте есть нужные данные
        self.assertIn('stats', response.context)
        stats = response.context['stats']
        self.assertEqual(stats['total_tickets'], 3)
        self.assertEqual(stats['open_tickets'], 1)
        self.assertEqual(stats['in_progress_tickets'], 1)
        self.assertEqual(stats['closed_tickets'], 1)

    def test_russian_language_in_templates(self):
        """Тест: проверяем, что на страницах используется русский язык."""
        response = self.client.get(reverse('ticket_list'))
        self.assertContains(response, 'Список заявок')
        self.assertContains(response, 'Создать заявку')

        response = self.client.get(reverse('stats'))
        self.assertContains(response, 'Статистика по заявкам')
        self.assertContains(response, 'Всего заявок')