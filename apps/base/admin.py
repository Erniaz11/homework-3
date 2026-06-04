from django.contrib import admin
from apps.base.models import Settings

@admin.register(Settings)
class SettingsAdmin(admin.ModelAdmin):
    list_display = ("title", "email", "phone")
    search_fields = ("title", "email", "phone")
    list_editable = ("email", "phone")
    fieldsets = (
        (None, {
            "fields": ("title", "description", "logo")
        }),
        ("Контактная информация", {
            "fields": ("email", "phone", "address")
        }),
        ("Социальные сети", {
            "fields": ("instagram", "telegram", "whatsapp")
        }),
    )
    