import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demo_project.settings')
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model

User = get_user_model()

username = 'test_user_for_db'
admin_user = 'admin'
admin_pass = 'adminadmin'

try:
    user = User.objects.get(username=username)
except User.DoesNotExist:
    print('TEST_USER_NOT_FOUND')
    raise SystemExit(1)

uid = user.id
client = Client()
logged = client.login(username=admin_user, password=admin_pass)
print('admin_login:', logged)
url = f'/admin/auth/user/{uid}/change/'
resp = client.get(url)
print('status_code:', resp.status_code)
content = resp.content.decode(errors='ignore')
if resp.status_code == 200 and username in content:
    print('ADMIN_PAGE_SHOWN')
    # print a small snippet identifying the user
    start = content.find(username) - 40
    if start < 0:
        start = 0
    print(content[start:start+200])
else:
    print('ADMIN_PAGE_NOT_SHOWN')
    print(content[:1500])
