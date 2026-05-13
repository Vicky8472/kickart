#!/usr/bin/env bash
# Render runs this script on every deploy

set -o errexit  # exit on error

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate

# Load shoe data if the table is empty (first deploy only)
python manage.py shell -c "
from myapp.models import Shoe, Admin
from django.contrib.auth.hashers import make_password
if Shoe.objects.count() == 0:
    from django.core.management import call_command
    call_command('loaddata', 'myapp/fixtures/shoes.json')
    print('Loaded shoe fixtures')
if Admin.objects.count() == 0:
    Admin.objects.create(username='admin', password=make_password('admin123'))
    print('Created admin account')
"
