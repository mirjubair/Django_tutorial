from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta
from .models import Todo
from .forms import TodoForm


class TodoModelTest(TestCase):
    """Test the Todo model"""

    def setUp(self):
        """Set up test data"""
        self.todo = Todo.objects.create(
            title='Test Todo',
            description='This is a test todo',
            priority='high',
            completed=False
        )

    def test_todo_creation(self):
        """Test that a todo can be created"""
        self.assertEqual(self.todo.title, 'Test Todo')
        self.assertEqual(self.todo.description, 'This is a test todo')
        self.assertEqual(self.todo.priority, 'high')
        self.assertFalse(self.todo.completed)

    def test_todo_str(self):
        """Test the string representation of Todo"""
        self.assertEqual(str(self.todo), 'Test Todo')

    def test_todo_is_overdue(self):
        """Test the is_overdue property"""
        # Not overdue if no due date
        self.assertFalse(self.todo.is_overdue)

        # Not overdue if completed
        self.todo.completed = True
        self.todo.due_date = timezone.now() - timedelta(days=1)
        self.todo.save()
        self.assertFalse(self.todo.is_overdue)

        # Overdue if past due date and not completed
        self.todo.completed = False
        self.todo.due_date = timezone.now() - timedelta(days=1)
        self.todo.save()
        self.assertTrue(self.todo.is_overdue)

        # Not overdue if due date is in the future
        self.todo.due_date = timezone.now() + timedelta(days=1)
        self.todo.save()
        self.assertFalse(self.todo.is_overdue)

    def test_todo_default_priority(self):
        """Test that default priority is medium"""
        todo = Todo.objects.create(title='Default Priority Todo')
        self.assertEqual(todo.priority, 'medium')

    def test_todo_ordering(self):
        """Test that todos are ordered by created_at descending"""
        todo1 = Todo.objects.create(title='First Todo')
        todo2 = Todo.objects.create(title='Second Todo')
        todos = list(Todo.objects.all())
        self.assertEqual(todos[0], todo2)  # Most recent first
        self.assertEqual(todos[1], todo1)


class TodoViewTest(TestCase):
    """Test the Todo views"""

    def setUp(self):
        """Set up test client and data"""
        self.client = Client()
        self.todo = Todo.objects.create(
            title='Test Todo',
            description='Test Description',
            priority='medium',
            completed=False
        )

    def test_todo_list_view(self):
        """Test the todo list view"""
        url = reverse('todos:todo_list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')
        self.assertTemplateUsed(response, 'todos/todo_list.html')

    def test_todo_list_filter_by_status(self):
        """Test filtering todos by status"""
        completed_todo = Todo.objects.create(
            title='Completed Todo',
            completed=True
        )
        url = reverse('todos:todo_list')
        
        # Test all todos
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')
        self.assertContains(response, 'Completed Todo')

        # Test pending filter
        response = self.client.get(url, {'status': 'pending'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')
        self.assertNotContains(response, 'Completed Todo')

        # Test completed filter
        response = self.client.get(url, {'status': 'completed'})
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'Test Todo')
        self.assertContains(response, 'Completed Todo')

    def test_todo_list_filter_by_priority(self):
        """Test filtering todos by priority"""
        high_priority_todo = Todo.objects.create(
            title='High Priority Todo',
            priority='high'
        )
        url = reverse('todos:todo_list')
        
        # Test all priorities
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Todo')
        self.assertContains(response, 'High Priority Todo')

        # Test high priority filter
        response = self.client.get(url, {'priority': 'high'})
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'Test Todo')
        self.assertContains(response, 'High Priority Todo')

    def test_todo_create_view_get(self):
        """Test the todo create view GET request"""
        url = reverse('todos:todo_create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_form.html')
        self.assertIsInstance(response.context['form'], TodoForm)

    def test_todo_create_view_post(self):
        """Test creating a todo via POST"""
        url = reverse('todos:todo_create')
        data = {
            'title': 'New Todo',
            'description': 'New Description',
            'priority': 'high',
            'completed': False
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)  # Redirect after creation
        self.assertTrue(Todo.objects.filter(title='New Todo').exists())

    def test_todo_create_view_invalid_form(self):
        """Test creating a todo with invalid data"""
        url = reverse('todos:todo_create')
        data = {
            'title': '',  # Empty title should be invalid
            'description': 'Description',
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)  # Should re-render form
        self.assertFalse(Todo.objects.filter(description='Description').exists())

    def test_todo_update_view_get(self):
        """Test the todo update view GET request"""
        url = reverse('todos:todo_update', args=[self.todo.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_form.html')
        self.assertEqual(response.context['todo'], self.todo)

    def test_todo_update_view_post(self):
        """Test updating a todo via POST"""
        url = reverse('todos:todo_update', args=[self.todo.pk])
        data = {
            'title': 'Updated Todo',
            'description': 'Updated Description',
            'priority': 'high',
            'completed': False
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)  # Redirect after update
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, 'Updated Todo')

    def test_todo_delete_view_get(self):
        """Test the todo delete view GET request"""
        url = reverse('todos:todo_delete', args=[self.todo.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_confirm_delete.html')
        self.assertEqual(response.context['todo'], self.todo)

    def test_todo_delete_view_post(self):
        """Test deleting a todo via POST"""
        todo_id = self.todo.pk
        url = reverse('todos:todo_delete', args=[todo_id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, 302)  # Redirect after deletion
        self.assertFalse(Todo.objects.filter(pk=todo_id).exists())

    def test_todo_toggle_view(self):
        """Test toggling todo completion status"""
        url = reverse('todos:todo_toggle', args=[self.todo.pk])
        initial_status = self.todo.completed
        
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)  # Redirect after toggle
        self.todo.refresh_from_db()
        self.assertNotEqual(self.todo.completed, initial_status)

    def test_todo_list_statistics(self):
        """Test that statistics are calculated correctly"""
        Todo.objects.create(title='Completed 1', completed=True)
        Todo.objects.create(title='Completed 2', completed=True)
        Todo.objects.create(title='Pending 1', completed=False)
        
        url = reverse('todos:todo_list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['total_count'], 4)  # 3 new + 1 from setUp
        self.assertEqual(response.context['completed_count'], 2)
        self.assertEqual(response.context['pending_count'], 2)


class TodoFormTest(TestCase):
    """Test the Todo form"""

    def test_valid_form(self):
        """Test form with valid data"""
        form_data = {
            'title': 'Test Todo',
            'description': 'Test Description',
            'priority': 'high',
            'completed': False
        }
        form = TodoForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_invalid_form_empty_title(self):
        """Test form with empty title"""
        form_data = {
            'title': '',
            'description': 'Test Description',
        }
        form = TodoForm(data=form_data)
        self.assertFalse(form.is_valid())

    def test_form_save(self):
        """Test that form can save a todo"""
        form_data = {
            'title': 'Form Todo',
            'description': 'Form Description',
            'priority': 'medium',
            'completed': False
        }
        form = TodoForm(data=form_data)
        self.assertTrue(form.is_valid())
        todo = form.save()
        self.assertEqual(todo.title, 'Form Todo')
        self.assertTrue(Todo.objects.filter(title='Form Todo').exists())


class TodoURLTest(TestCase):
    """Test URL routing"""

    def test_todo_list_url(self):
        """Test todo list URL"""
        url = reverse('todos:todo_list')
        self.assertEqual(url, '/')

    def test_todo_create_url(self):
        """Test todo create URL"""
        url = reverse('todos:todo_create')
        self.assertEqual(url, '/create/')

    def test_todo_update_url(self):
        """Test todo update URL"""
        url = reverse('todos:todo_update', args=[1])
        self.assertEqual(url, '/update/1/')

    def test_todo_delete_url(self):
        """Test todo delete URL"""
        url = reverse('todos:todo_delete', args=[1])
        self.assertEqual(url, '/delete/1/')

    def test_todo_toggle_url(self):
        """Test todo toggle URL"""
        url = reverse('todos:todo_toggle', args=[1])
        self.assertEqual(url, '/toggle/1/')


class TodoIntegrationTest(TestCase):
    """Integration tests for the todo app"""

    def setUp(self):
        """Set up test client"""
        self.client = Client()

    def test_full_todo_lifecycle(self):
        """Test the complete lifecycle of a todo"""
        # Create a todo
        create_url = reverse('todos:todo_create')
        data = {
            'title': 'Lifecycle Todo',
            'description': 'Testing full lifecycle',
            'priority': 'high',
            'completed': False
        }
        response = self.client.post(create_url, data)
        self.assertEqual(response.status_code, 302)
        
        todo = Todo.objects.get(title='Lifecycle Todo')
        self.assertFalse(todo.completed)

        # Toggle completion
        toggle_url = reverse('todos:todo_toggle', args=[todo.pk])
        response = self.client.get(toggle_url)
        self.assertEqual(response.status_code, 302)
        todo.refresh_from_db()
        self.assertTrue(todo.completed)

        # Update the todo
        update_url = reverse('todos:todo_update', args=[todo.pk])
        data['title'] = 'Updated Lifecycle Todo'
        response = self.client.post(update_url, data)
        self.assertEqual(response.status_code, 302)
        todo.refresh_from_db()
        self.assertEqual(todo.title, 'Updated Lifecycle Todo')

        # Delete the todo
        delete_url = reverse('todos:todo_delete', args=[todo.pk])
        response = self.client.post(delete_url)
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Todo.objects.filter(pk=todo.pk).exists())
