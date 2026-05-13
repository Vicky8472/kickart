
# Register your models here.
from django.contrib import admin
from .models import Shoe
from .models import Admin
from .models import Users

admin.site.register(Shoe)


admin.site.register(Admin)


admin.site.register(Users)