import os
import django
import sys

# Lấy BASE_DIR là thư mục chứa manage.py
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(BASE_DIR)

# Cấu hình Django settings
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from polls.models import Person, Fruit, ShirtSize, Runner

# Tạo Person
p = Person.objects.create(first_name="John", last_name="Doe")
print("Person:", p.first_name, p.last_name)
Fruit.objects.all().delete()

# Tạo Fruit, thay đổi primary_key
f = Fruit.objects.create(name="Apple")
f.name = "Pear"
f.save()
print("Fruits:", list(Fruit.objects.values_list("name", flat=True)))

# Shirt size
s = ShirtSize.objects.create(name="Alice", shirt_size="L")
print("Shirt size display:", s.get_shirt_size_display())

# Runner với enum
r = Runner.objects.create(name="Bob", medal=Runner.MedalType.GOLD)
print("Medal (value):", r.medal)
print("Medal (display):", r.get_medal_display())
