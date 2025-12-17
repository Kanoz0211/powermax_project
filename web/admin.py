from django.contrib import admin
from .models import Category, OutboardModel, SubModel, PartGroup, PartItem

admin.site.site_header = "Powermax Marine Admin"
admin.site.site_title = "Powermax Backend"

# 1. ตารางกรอกอะไหล่ (Inline) - แก้ตรงนี้ให้โชว์ 2 ภาษา
class PartItemInline(admin.TabularInline):
    model = PartItem
    extra = 5 
    # บรรทัดนี้สำคัญมาก! สั่งให้โชว์ช่องกรอกอะไรบ้าง
    fields = ('ref_no', 'part_number', 'description_en', 'description_th', 'qty_required', 'price')

# 2. ตารางเพิ่มรูปภาพ
class PartGroupInline(admin.TabularInline):
    model = PartGroup
    extra = 1
    show_change_link = True
    fields = ('name_en', 'name_th', 'image') # บังคับโชว์ 2 ช่อง

# 3. ตารางเพิ่มรุ่นย่อย
class SubModelInline(admin.TabularInline):
    model = SubModel
    extra = 1
    show_change_link = True

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name_th', 'name_en')

@admin.register(OutboardModel)
class OutboardModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)
    inlines = [SubModelInline]

@admin.register(SubModel)
class SubModelAdmin(admin.ModelAdmin):
    list_display = ('designation', 'year', 'parent_model')
    list_filter = ('parent_model',)
    inlines = [PartGroupInline]

# เมนูจัดการกลุ่มอะไหล่ (ที่พี่ต้องกดเข้าไปแก้)
# จุดที่ 2: แก้ PartGroupAdmin (เมนูจัดการกลุ่มอะไหล่)
@admin.register(PartGroup)
class PartGroupAdmin(admin.ModelAdmin):
    list_display = ('name_en', 'name_th', 'sub_model') # โชว์ทั้ง 2 ภาษาในตาราง
    list_filter = ('sub_model__parent_model',)
    search_fields = ('name_en', 'name_th', 'sub_model__designation')
    inlines = [PartItemInline]