
from django.contrib import admin
from .models import ContactInfo
from django.utils.html import format_html

@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'location', 'created_at')
    search_fields = ('name', 'email', 'phone', 'location')

    def website_link(self, obj):
        if obj.website:
            return format_html('<a href="{}" target="_blank">{}</a>', obj.website, obj.website)
        return "-"

    website_link.short_description = 'Website'
