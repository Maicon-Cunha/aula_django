from django.contrib import admin
from cars.models import Car

class CardAdmin(admin.ModelAdmin):
    list_display = ("model", "branch", "factory_year", "model_year", "value")
    search_fields = ("model",)

admin.site.register(Car, CardAdmin)