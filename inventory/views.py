from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from django.utils import timezone
from django.db.models import Sum, Count
from django.http import HttpResponse
from reportlab.pdfgen import canvas

from .forms import CategoryForm, ProductForm, SupplierForm, PurchaseForm ,StockMovementForm
from .models import Category, Product, Supplier, Purchase , StockMovement

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'inventory/category_list.html', {
        'categories': categories,
    })

@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created.')
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'inventory/category_form.html', {
        'form': form,
        'title': 'Add Category',
    })

@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated.')
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'inventory/category_form.html', {
        'form': form,
        'title': 'Edit Category',
    })

@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted.')
        return redirect('category_list')
    return render(request, 'inventory/category_confirm_delete.html', {
        'category': category,
    })
@login_required
def product_list(request):
    query = request.GET.get('q', '').strip()
    products = Product.objects.select_related('category').all()
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(category__name__icontains=query)
        )
    return render(request, 'inventory/product_list.html', {
        'products': products,
        'query': query,
    })


@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product created.')
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'inventory/product_form.html', {
        'form': form,
        'title': 'Add Product',
    })

@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated.')
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'inventory/product_form.html', {
        'form': form,
        'title': 'Edit Product',
    })

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted.')
        return redirect('product_list')
    return render(request, 'inventory/product_confirm_delete.html', {
        'product': product,
    })

@login_required
def supplier_list(request):
    suppliers = Supplier.objects.all()
    search_query = request.GET.get('q', '').strip()


    if search_query:
        suppliers = suppliers.filter(name__icontains=search_query)

    return render(request, 'inventory/supplier_list.html', {
        'suppliers': suppliers,
        'search_query': search_query,
    })

@login_required
def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier created.')
            return redirect('supplier_list')
    else:
        form = SupplierForm()

    return render(request, 'inventory/supplier_form.html', {
        'form': form,
        'title': 'Add Supplier',
    })

@login_required
def supplier_update(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)

    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier updated.')
            return redirect('supplier_list')
    else:
        form = SupplierForm(instance=supplier)

    return render(request, 'inventory/supplier_form.html', {
        'form': form,
        'title': 'Edit Supplier',
    })

@login_required
def supplier_delete(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)

    if request.method == 'POST':
        supplier.delete()
        messages.success(request, 'Supplier deleted.')
        return redirect('supplier_list')

    return render(request, 'inventory/supplier_confirm_delete.html', {
        'supplier': supplier,
    })


@login_required
def purchase_list(request):
    purchases = Purchase.objects.select_related('supplier', 'product').all()
    return render(request, 'inventory/purchase_list.html', {'purchases': purchases})

@login_required
def purchase_create(request):
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Purchase created.')
            return redirect('purchase_list')
    else:
        form = PurchaseForm()
    return render(request, 'inventory/purchase_form.html', {'form': form, 'title': 'Add Purchase'})

@login_required
def purchase_update(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if request.method == 'POST':
        form = PurchaseForm(request.POST, instance=purchase)
        if form.is_valid():
            form.save()
            messages.success(request, 'Purchase updated.')
            return redirect('purchase_list')
    else:
        form = PurchaseForm(instance=purchase)
    return render(request, 'inventory/purchase_form.html', {'form': form, 'title': 'Edit Purchase'})

@login_required
def purchase_delete(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if request.method == 'POST':
        purchase.delete()
        messages.success(request, 'Purchase deleted.')
        return redirect('purchase_list')
    return render(request, 'inventory/purchase_confirm_delete.html', {'purchase': purchase})


@login_required
def purchase_receive(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if purchase.received:
        messages.warning(request, 'This purchase has already been received.')
        return redirect('purchase_list')
    if request.method == 'POST':
        product = purchase.product
        product.stock_quantity += purchase.quantity
        product.cost_price = purchase.unit_cost
        product.save()
        purchase.received = True
        purchase.received_at = timezone.now()
        purchase.save()
        messages.success(request, f'Received {purchase.quantity} x {product.name} into stock.')
        return redirect('purchase_list')
    return render(request, 'inventory/purchase_receive.html', {'purchase': purchase})


@login_required
def stock_movement_list(request):
    movements = StockMovement.objects.select_related('product').all()
    return render(request, 'inventory/stock_movement_list.html', {'movements': movements})

@login_required
def stock_movement_create(request):
    if request.method == 'POST':
        form = StockMovementForm(request.POST)
        if form.is_valid():
            movement = form.save(commit=False)
            product = movement.product
            if movement.movement_type == StockMovement.OUT and movement.quantity > product.stock_quantity:
                form.add_error('quantity', f'Only {product.stock_quantity} in stock.')
            else:
                if movement.movement_type == StockMovement.IN:
                    product.stock_quantity += movement.quantity
                else:
                    product.stock_quantity -= movement.quantity
                product.save()
                movement.save()
                messages.success(request, 'Stock movement recorded.')
                return redirect('stock_movement_list')
    else:
        form = StockMovementForm()
        return render(request, 'inventory/stock_movement_form.html', {'form': form, 'title': 'Record Stock Movement'})

def dashboard(request):
    low_stock_products = Product.objects.filter(stock_quantity__lte=5)    
    context = {
        'total_products': Product.objects.count(),
        'total_categories': Category.objects.count(),
        'total_suppliers': Supplier.objects.count(),
        'low_stock_count': low_stock_products.count(),
        'low_stock_products': low_stock_products,
        'recent_movements': StockMovement.objects.select_related('product')[:5],
    }
    return render(request, 'inventory/dashboard.html', context) 


def reports(request):
    context = {
        'total_stock_units': Product.objects.aggregate(total=Sum('stock_quantity'))['total'] or 0,
        'low_stock_products': Product.objects.filter(stock_quantity__lte=5),
        'movement_summary': StockMovement.objects.values('movement_type').annotate(total=Count('id')),
        'products': Product.objects.select_related('category').all(),
    }
    return render(request, 'inventory/reports.html', context)

def reports_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="stock_report.pdf"'
    p = canvas.Canvas(response)
    y = 800
    p.setFont('Helvetica-Bold', 16)
    p.drawString(50, y, 'Stock Report')
    y -= 30
    p.setFont('Helvetica', 12)
    for product in Product.objects.select_related('category').all():
        p.drawString(50, y, f"{product.name} | {product.category} | Stock: {product.stock_quantity}")
        y -= 20
        if y < 50:
            p.showPage()
            y = 800
    p.showPage()
    p.save()
    return response

def reports_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="stock_report.pdf"'
    p = canvas.Canvas(response)
    y = 800
    p.setFont('Helvetica-Bold', 16)
    p.drawString(50, y, 'Stock Report')
    y -= 30
    p.setFont('Helvetica', 12)
    for product in Product.objects.select_related('category').all():
        p.drawString(50, y, f"{product.name} | {product.category} | Stock: {product.stock_quantity}")
        y -= 20
        if y < 50:
            p.showPage()
            y = 800
    p.showPage()
    p.save()
    return response