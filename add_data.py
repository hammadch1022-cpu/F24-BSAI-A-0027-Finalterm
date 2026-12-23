import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'helpdesk_project.settings')
django.setup()

from django.contrib.auth.models import User
from tickets.models import Category, Ticket

# 1. Superuser/Admin check
admin_user, _ = User.objects.get_or_create(username='admin')
admin_user.is_staff = True
admin_user.is_superuser = True
admin_user.set_password('admin123')
admin_user.save()

# 2. Normal Users (Task 1 requirement)
u_staff, created = User.objects.get_or_create(username='staff1')
if created:
    u_staff.set_password('staff123')
    u_staff.save()

u_student, created = User.objects.get_or_create(username='student1')
if created:
    u_student.set_password('student123')
    u_student.save()

# 3. Categories (Task 1 requirement)
c_network, _ = Category.objects.get_or_create(name='Network')
c_hardware, _ = Category.objects.get_or_create(name='Hardware')

# 4. 5 Tickets (Task 1 requirement)
Ticket.objects.all().delete()  # purani adhoori tickets clear karne ke liye

tickets_data = [
    {
        'title': 'Wi-Fi not working in Lab 2',
        'description': 'Students cannot connect to campus Wi-Fi in Lab 2 since morning.',
        'priority': 'High',
        'category': c_network,
        'reporter': u_staff,
    },
    {
        'title': 'Projector not turning on in Hall A',
        'description': 'The projector in Hall A shows no signal during lectures.',
        'priority': 'High',
        'category': c_hardware,
        'reporter': u_student,
    },
    {
        'title': 'Lab PC 12 blue screen error',
        'description': 'System crashes whenever opening Python IDE on PC 12.',
        'priority': 'Medium',
        'category': c_hardware,
        'reporter': u_staff,
    },
    {
        'title': 'Slow internet on library router',
        'description': 'Library Wi-Fi is extremely slow during exam week.',
        'priority': 'Medium',
        'category': c_network,
        'reporter': u_student,
    },
    {
        'title': 'Mouse scroll wheel jammed PC 08',
        'description': 'Mouse scroll wheel is not working properly in Lab 3.',
        'priority': 'Low',
        'category': c_hardware,
        'reporter': u_student,
    },
]

for data in tickets_data:
    Ticket.objects.create(**data)

print("=========================================")
print("TOTAL TICKETS IN DB:", Ticket.objects.count())
print("TOTAL CATEGORIES:", Category.objects.count())
print("TOTAL USERS:", User.objects.count())
print("SUCCESS! Ab browser refresh karein!")
print("=========================================")