from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # หน้าแรก
    path('', views.index, name='index'),
    
    # หน้ารายละเอียดรุ่นหลัก
    path('model/<int:model_id>/', views.model_detail, name='model_detail'),
    
    # หน้าเลือกกลุ่มอะไหล่ (ที่มีรูปเยอะๆ)
    path('parts/<int:submodel_id>/', views.part_listings, name='part_listings'),
    
    # หน้ารายละเอียดอะไหล่ (ที่มี Diagram ซ้าย-ขวา)
    path('part-detail/<int:group_id>/', views.part_detail, name='part_detail'),

    # --- ส่วนที่เพิ่มใหม่ (ระบบตะกร้า) ---
    path('cart/', views.cart_detail, name='cart_detail'),      # หน้าดูตะกร้า
    path('cart/add/', views.add_to_cart, name='add_to_cart'),  # ลิงก์สำหรับกดปุ่ม Add
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/success/', views.checkout_success, name='checkout_success'),
]

# ตั้งค่าให้โชว์รูปภาพได้ (เหมือนเดิม)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)