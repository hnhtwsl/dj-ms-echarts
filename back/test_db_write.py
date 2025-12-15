import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demo_project.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

username = 'test_user_for_db'
password = 'testpass123'
email = 'test-db@example.com'

obj, created = User.objects.get_or_create(username=username, defaults={'email': email})
if created:
    obj.set_password(password)
    obj.save()

print('created' if created else 'exists', 'username=', obj.username, 'id=', obj.id)
