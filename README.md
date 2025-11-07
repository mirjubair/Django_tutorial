# ✨ Todo App - Django

A beautiful, modern, and feature-rich Todo application built with Django. Stay organized and get things done with style!

## Features

- 🎯 **Create, Read, Update, Delete** todos
- ✅ **Mark todos as completed/pending** with one click
- 🎨 **Priority levels** (Low, Medium, High) with color-coded badges
- 📅 **Due dates** with overdue indicators
- 🔍 **Filter todos** by status (All, Pending, Completed) and priority
- 📊 **Statistics dashboard** showing total, completed, and pending todos
- 🎨 **Modern, responsive UI** with beautiful gradient design
- 📱 **Mobile-friendly** interface

## Screenshots

The app features a beautiful purple gradient background with a clean, modern card-based design. Todos are displayed with:
- Color-coded priority badges
- Status indicators (Completed/Pending)
- Overdue warnings
- Quick action buttons (Complete, Edit, Delete)

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory:**
   ```bash
   cd Django_projects
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser and navigate to:**
   ```
   http://127.0.0.1:8000/
   ```

## Usage

### Creating a Todo

1. Click the **"+ Add New Todo"** button
2. Fill in the title (required)
3. Optionally add a description, set priority, and due date
4. Click **"Save Todo"**

### Managing Todos

- **Complete/Undo**: Click the "✓ Complete" or "✓ Undo" button to toggle completion status
- **Edit**: Click the "✏️ Edit" button to modify a todo
- **Delete**: Click the "🗑️ Delete" button to remove a todo (with confirmation)

### Filtering

- Use the **Status filter** to view All, Pending, or Completed todos
- Use the **Priority filter** to view todos by priority level (High, Medium, Low)

## Project Structure

```
Django_projects/
├── todo_project/          # Main project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── todos/                 # Todo app
│   ├── models.py          # Todo model
│   ├── views.py           # View functions
│   ├── forms.py           # Todo forms
│   ├── urls.py            # App URL configuration
│   ├── admin.py           # Admin configuration
│   └── templates/         # HTML templates
│       └── todos/
│           ├── base.html
│           ├── todo_list.html
│           ├── todo_form.html
│           └── todo_confirm_delete.html
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Admin Panel

Access the Django admin panel at:
```
http://127.0.0.1:8000/admin/
```

Use the superuser credentials you created to manage todos from the admin interface.

## Technologies Used

- **Django 4.2+** - Web framework
- **SQLite** - Database (default, can be changed in settings.py)
- **HTML/CSS** - Frontend (modern, responsive design)
- **JavaScript** - Client-side filtering

## Customization

### Changing the Database

Edit `todo_project/settings.py` to use PostgreSQL, MySQL, or another database:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_database_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Styling

All styles are embedded in the templates. You can customize colors, fonts, and layout by editing the `<style>` sections in:
- `todos/templates/todos/base.html` - Base styles
- Individual template files for specific component styles

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## Support

If you encounter any issues or have questions, please open an issue on the project repository.

---

**Enjoy staying organized! 🎉**

