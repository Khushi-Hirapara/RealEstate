from django.contrib import admin
from .models import House, Review, Comment, ContactMessage

admin.site.register(House)
admin.site.register(Review)
admin.site.register(Comment)
admin.site.register(ContactMessage)