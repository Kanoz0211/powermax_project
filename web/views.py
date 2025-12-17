from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, OutboardModel, SubModel, PartGroup, PartItem

# 1. หน้าแรก (แสดงหมวดหมู่และรุ่น)
def index(request):
    categories = Category.objects.prefetch_related('outboardmodel_set').all()
    context = {
        'categories': categories,
    }
    return render(request, 'web/index.html', context)

# 2. หน้ารายละเอียดรุ่นหลัก (ตารางเลือกปี)
def model_detail(request, model_id):
    model = get_object_or_404(OutboardModel, pk=model_id)
    context = {
        'model': model,
        'submodels': model.submodels.all()
    }
    return render(request, 'web/model_detail.html', context)

# 3. หน้าแสดงกลุ่มอะไหล่ (Grid รูปภาพ)
def part_listings(request, submodel_id):
    submodel = get_object_or_404(SubModel, pk=submodel_id)
    context = {
        'submodel': submodel,
        'part_groups': submodel.part_groups.all()
    }
    return render(request, 'web/part_listings.html', context)

# 4. หน้ารายละเอียดอะไหล่ (Diagram + ตาราง)
def part_detail(request, group_id):
    group = get_object_or_404(PartGroup, pk=group_id)
    context = {
        'group': group,
        'items': group.part_items.all()
    }
    return render(request, 'web/part_detail.html', context)

# 5. ฟังก์ชั่นเพิ่มลงตะกร้า (Action)
def add_to_cart(request):
    if request.method == 'POST':
        if 'cart' not in request.session:
            request.session['cart'] = {}
        
        cart = request.session['cart']
        selected_item_ids = request.POST.getlist('selected_items')
        
        for item_id in selected_item_ids:
            qty_input_name = f'qty_{item_id}'
            # ดึงค่าจำนวน ถ้าไม่มีให้เป็น 1
            quantity = int(request.POST.get(qty_input_name, 1))
            cart[item_id] = quantity
            
        request.session.modified = True
        return redirect('cart_detail') # <--- ตัวนี้แหละครับที่ Error เมื่อกี้
    
    return redirect('index')

# 6. หน้าตะกร้าสินค้า (Cart Page)
def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for item_id, quantity in cart.items():
        try:
            item = PartItem.objects.get(id=item_id)
            sub_total = item.price * quantity
            total_price += sub_total
            
            cart_items.append({
                'item': item,
                'quantity': quantity,
                'sub_total': sub_total
            })
        except PartItem.DoesNotExist:
            continue
            
    context = {
        'cart_items': cart_items,
        'total_price': total_price
    }
    return render(request, 'web/cart_detail.html', context)




# 7. ฟังก์ชั่นรับข้อมูลลูกค้าและปิดการขาย (ส่งใบเสนอราคา)
def checkout(request):
    if request.method == 'POST':
        # 1. รับค่าจากฟอร์ม
        fullname = request.POST.get('fullname')
        phone = request.POST.get('phone')
        email = request.POST.get('email', '-')
        note = request.POST.get('note', '-')
        
        # 2. ดึงข้อมูลสินค้าจากตะกร้ามาสรุป
        cart = request.session.get('cart', {})
        if not cart:
            return redirect('index')

        # สร้างข้อความสรุปออเดอร์ (เพื่อส่งเมลหรือบันทึก)
        order_details = f"คำสั่งซื้อใหม่จาก: {fullname}\nเบอร์โทร: {phone}\nอีเมล: {email}\nหมายเหตุ: {note}\n\nรายการสินค้า:\n"
        total_price = 0
        
        for item_id, quantity in cart.items():
            try:
                item = PartItem.objects.get(id=item_id)
                sub_total = item.price * quantity
                total_price += sub_total
                order_details += f"- {item.part_number} ({item.description}) x {quantity} ชิ้น = {sub_total} บาท\n"
            except PartItem.DoesNotExist:
                continue
        
        order_details += f"\nยอดรวมโดยประมาณ: {total_price} บาท"

        # 3. (จำลอง) การส่งอีเมล - ในที่นี้จะปริ้นท์ลงจอดำ Terminal ให้พี่ดูก่อน
        print("="*50)
        print("SENDING EMAIL TO SHOP OWNER...")
        print(order_details)
        print("="*50)

        # TODO: ถ้าจะส่งเมลจริง ให้ใช้ send_mail ของ Django ตรงนี้

        # 4. เคลียร์ตะกร้าทิ้ง
        del request.session['cart']
        
        # 5. ส่งไปหน้าขอบคุณ
        return redirect('checkout_success')

    return redirect('cart_detail')

# 8. หน้าขอบคุณ (Success Page)
def checkout_success(request):
    return render(request, 'web/checkout_success.html')