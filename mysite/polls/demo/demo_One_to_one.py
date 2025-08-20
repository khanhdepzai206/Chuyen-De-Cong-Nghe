import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from polls.models import Person, Profile

# Tạo Person và Profile liên kết 1-1
p = Person.objects.create(first_name="Jane", last_name="Smith")
profile = Profile.objects.create(person=p, bio="Hello, I am Jane.")
print("Profile Bio:", profile.bio)
print("Person:", profile.person.first_name)
