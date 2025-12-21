# QUICK SETUP GUIDE

## Step-by-Step Setup (5 minutes)

### 1. Apply Migrations
```powershell
cd "C:\Lakshya\Python Project\attendance_portal"
python .\manage.py migrate
```

### 2. Create Demo Data
```powershell
python .\manage.py create_demo_data
```

### 3. Run Server
```powershell
python .\manage.py runserver
```

### 4. Open Browser
```
http://127.0.0.1:8000/login/
```

### 5. Login as Student
```
Username: student
Password: student123
Select: Student (radio)
Click: Login
```

### 6. Test Features
```
✓ View Dashboard → See subjects
✓ Click "Mark Attendance" button
✓ Fill form and submit
✓ Click "My Report" → See attendance
```

---

## Verify Everything Works

```powershell
python .\manage.py check_db
python .\manage.py check_users
python .\manage.py check_templates
```

All should show ✓ (success)

---

## Create Test Subjects (if needed)

```powershell
python .\manage.py shell
```

Then run:
```python
from attendance.models import Subject, Faculty
from django.contrib.auth.models import User

# Get faculty user
faculty = User.objects.get(username='faculty').faculty_profile

# Create subjects
Subject.objects.create(code='CS101', name='Programming', class_name='CS-A', faculty=faculty)
Subject.objects.create(code='CS102', name='Database', class_name='CS-A', faculty=faculty)
Subject.objects.create(code='CS103', name='Web Dev', class_name='CS-A', faculty=faculty)

exit()
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Subjects not showing | Create subjects with command above |
| Can't login | Run `python manage.py create_demo_data` |
| Form errors | Check browser console (F12) |
| Database errors | Run `python manage.py migrate` again |
| Page not loading | Restart: `python manage.py runserver` |

---

## Important Files

- Views: `attendance/views.py`
- Templates: `attendance/templates/`
- URLs: `attendance/urls.py`
- Models: `attendance/models.py`

---

## Admin Panel (Optional)

Create superuser:
```powershell
python .\manage.py createsuperuser
```

Access admin:
```
http://127.0.0.1:8000/admin/
```

---

**That's it! You're ready to go! 🚀**

