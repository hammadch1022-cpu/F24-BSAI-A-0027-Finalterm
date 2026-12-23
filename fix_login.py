import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'helpdesk_project.settings')
django.setup()

from django.contrib.auth.models import User
from tickets.models import Category, Ticket

# 1. Users aur unke pakke passwords set karein
users = {
    'admin': 'Admin@12345',
    'staff1': 'Staff@12345',
    'student1': 'Student@12345',
}

for username, pwd in users.items():
    u, _ = User.objects.get_or_create(username=username)
    u.set_password(pwd)
    if username == 'admin':
        u.is_staff = True
        u.is_superuser = True
    u.save()

admin_user = User.objects.get(username='admin')

# 2. Categories
c_network, _ = Category.objects.get_or_create(name='Network')
c_hardware, _ = Category.objects.get_or_create(name='Hardware')

# 3. Agar tickets khali hain to 5 tickets add karein
if Ticket.objects.count() == 0:
    data = [
        ('Wi-Fi not working in Lab 2', 'Students cannot connect to campus Wi-Fi in Lab 2.', 'High', c_network, admin_user),
        ('Projector not turning on in Hall A', 'Projector shows no signal during lectures.', 'High', c_hardware, admin_user),
        ('Lab PC 12 blue screen error', 'System crashes when opening Python IDE.', 'Medium', c_hardware, admin_user),
        ('Slow internet on library router', 'Library Wi-Fi is extremely slow.', 'Medium', c_network, admin_user),
        ('Mouse scroll wheel jammed PC 08', 'Mouse scroll wheel not working in Lab 3.', 'Low', c_hardware, admin_user),
    ]
    for title, desc, prio, cat, rep in data:
        Ticket.objects.create(title=title, description=desc, priority=prio, category=cat, reporter=rep)

print("=====================================")
print("USERS:", list(User.objects.values_list('username', flat=True)))
print("TICKETS:", Ticket.objects.count())
print("LOGIN KAREIN -> username: admin, password: Admin@12345")
print("=====================================")