from django.contrib import admin
from django.urls import path
from soulmate.views import soulmate_form

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', soulmate_form),
]
