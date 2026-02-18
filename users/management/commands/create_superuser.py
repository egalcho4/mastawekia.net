from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
       help = 'Create a superuser'

       def handle(self, *args, **kwargs):
           username = 'mastawekia'  # Change this to your desired username
           email = 'contact@mastawekia.net'  # Change this to your desired email
           password = '3;4t9d:3cE2xHZb++RKx'  # Change this to your desired password

           if User.objects.filter(username=username).exists():
               self.stdout.write(self.style.WARNING(f'Superuser {username} already exists.'))
           else:
               User.objects.create_superuser(username=username, email=email, password=password)
               self.stdout.write(self.style.SUCCESS(f'Superuser {username} created successfully.'))
   
