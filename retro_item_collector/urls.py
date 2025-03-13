from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Define urlpatterns first
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('my_app.urls')),
]

# Append static and media URLs for development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
