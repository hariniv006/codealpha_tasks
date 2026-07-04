from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Profile

class Command(BaseCommand):
    help = 'Create profiles for all users without profiles'

    def handle(self, *args, **options):
        count = 0
        for user in User.objects.all():
            profile, created = Profile.objects.get_or_create(user=user)
            if created:
                count += 1
                self.stdout.write(f'Created profile for {user.username}')
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created {count} profiles'))