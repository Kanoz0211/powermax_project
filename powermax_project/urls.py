from django.contrib import admin
from django.urls import path, include  # <--- อย่าลืม import include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('web.urls')),     # <--- เพิ่มบรรทัดนี้
]