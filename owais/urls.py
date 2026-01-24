from django.contrib import admin
from django.urls import path , include
from owais import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path("", views.index,name="owais"),
    path('contact', views.contact, name='contact'),
    
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
