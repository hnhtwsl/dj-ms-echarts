import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demo_project.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()
username = 'admin'
password = 'adminadmin'
email = 'admin@example.com'

if User.objects.filter(username=username).exists():
    print('User already exists:', username)
else:
    user = User.objects.create_superuser(username=username, email=email, password=password)
    print('Created superuser:', username)
