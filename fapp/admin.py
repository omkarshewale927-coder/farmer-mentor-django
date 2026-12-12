from django.contrib import admin
from .models import Farmer, Mentor, Schemes, Worker, Booking,Register,Contact

# Register your models here.
admin.site.register(Farmer)
admin.site.register(Mentor)
admin.site.register(Schemes)
admin.site.register(Worker)
admin.site.register(Booking)
admin.site.register(Register)
admin.site.register(Contact)