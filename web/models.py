from django.db import models

# 1. หมวดหมู่ (Category)
class Category(models.Model):
    name_th = models.CharField(max_length=100, verbose_name="ชื่อหมวดหมู่ (ไทย)")
    name_en = models.CharField(max_length=100, verbose_name="ชื่อหมวดหมู่ (Eng)")
    description = models.TextField(blank=True, null=True, verbose_name="คำอธิบาย")

    def __str__(self):
        return self.name_th

    class Meta:
        verbose_name = "หมวดหมู่สินค้า"
        verbose_name_plural = "1. จัดการหมวดหมู่ (Category)"

# 2. รุ่นเรือหลัก (OutboardModel)
class OutboardModel(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="เลือกหมวดหมู่")
    name = models.CharField(max_length=50, unique=True, verbose_name="ชื่อรุ่น (เช่น DF 140)")
    description = models.TextField(blank=True, null=True, verbose_name="รายละเอียด")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "รุ่นเครื่องยนต์"
        verbose_name_plural = "2. จัดการรุ่นเครื่องยนต์ (Models)"

# 3. รุ่นย่อย/ปีผลิต (SubModel)
class SubModel(models.Model):
    parent_model = models.ForeignKey(OutboardModel, on_delete=models.CASCADE, related_name='submodels')
    year = models.CharField(max_length=10, verbose_name="ปีผลิต (Model Year)")
    serial_range = models.CharField(max_length=100, verbose_name="เลขเครื่อง (Serial Number Range)")
    designation = models.CharField(max_length=50, verbose_name="รหัสรุ่น (Model Designation)")
    
    def __str__(self):
        return f"{self.designation} ({self.year})"

    class Meta:
        verbose_name = "รุ่นย่อย (ปี/เลขเครื่อง)"
        verbose_name_plural = "3. จัดการรุ่นย่อย (Sub-Models)"


# 4. กลุ่มอะไหล่ (PartGroup) - แก้ใหม่ให้มี 2 ภาษา
class PartGroup(models.Model):
    sub_model = models.ForeignKey(SubModel, on_delete=models.CASCADE, related_name='part_groups')
    
    # แยกเป็น 2 ภาษา
    name_en = models.CharField(max_length=100, verbose_name="ชื่อกลุ่มอะไหล่ (Eng)", default="Untitled Group")
    name_th = models.CharField(max_length=100, verbose_name="ชื่อกลุ่มอะไหล่ (ไทย)", default="-")
    
    image = models.ImageField(upload_to='part_groups/', verbose_name="รูปภาพประกอบ")
    
    def __str__(self):
        return self.name_en  # ให้หลังบ้านโชว์ชื่ออังกฤษเป็นหลัก
        
    class Meta:
        verbose_name = "กลุ่มอะไหล่ (Fig.)"
        verbose_name_plural = "4. จัดการกลุ่มอะไหล่ (Parts Listings)"

# 5. รายการอะไหล่ (PartItem) - ชิ้นเล็กๆ
class PartItem(models.Model):
    # --- บรรทัดนี้แหละครับที่น่าจะหายไป (ตัวเชื่อมกับกลุ่มอะไหล่) ---
    group = models.ForeignKey(PartGroup, on_delete=models.CASCADE, related_name='part_items')
    # -----------------------------------------------------
    
    ref_no = models.CharField(max_length=10, verbose_name="หมายเลขในรูป (Ref No.)")
    part_number = models.CharField(max_length=50, verbose_name="รหัสอะไหล่ (Part Number)")
    
    # ระบบ 2 ภาษา
    description_en = models.CharField(max_length=200, verbose_name="ชื่ออะไหล่ (Eng)", default="-")
    description_th = models.CharField(max_length=200, verbose_name="ชื่ออะไหล่ (ไทย)", default="-", blank=True)
    
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="ราคา (บาท)")
    qty_required = models.IntegerField(default=1, verbose_name="จำนวนที่ใช้ต่อเครื่อง (Qty)") 

    def __str__(self):
        return f"{self.ref_no} - {self.description_en}"

    class Meta:
        verbose_name = "รายการอะไหล่"
        verbose_name_plural = "รายการอะไหล่ (Items)"
        ordering = ['ref_no']