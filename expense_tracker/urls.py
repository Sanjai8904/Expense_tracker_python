from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('base.urls')),
    path('dashboard/', include('base.urls')),
    path('expenses/', include('expenses.urls')),
    path('accounts/', include('accounts.urls')),
]
