from django.contrib import admin
from django.urls import path

from contacts.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('contact/', contact_create, name='contact'),
    path('success/', success_page, name='success')
]
