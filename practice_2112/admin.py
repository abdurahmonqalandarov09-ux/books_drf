from django.contrib import admin
from .models import *

admin.site.register(Authors)
admin.site.register(Book)
admin.site.register(Sharing)
admin.site.register(CustomUser)
