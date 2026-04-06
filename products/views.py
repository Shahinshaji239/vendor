from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product
from .forms import ProductForm


@login_required
def product_list(request):
    products = Product.objects.filter(vendor=request.user, is_active=True)
    return render(request, 'products/list.html', {'products': products})


@login_required
def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.vendor = request.user
            product.save()
            messages.success(request, f'Product "{product.name}" has been added successfully!')
            return redirect('products:list')
        else:
            messages.error(request, 'Failed to add product. Please correct the errors below.')
    else:
        form = ProductForm()

    return render(request, 'products/form.html', {
        'form': form,
        'title': 'Add New Product',
        'button_label': 'Add Product',
    })

@login_required
def product_edit(request, id):
    product = get_object_or_404(Product, id=id, vendor=request.user)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Product "{product.name}" has been updated successfully!')
            return redirect('products:list')
        else:
            messages.error(request, 'Failed to update product. Please correct the errors below.')
    else:
        form = ProductForm(instance=product)

    return render(request, 'products/form.html', {
        'form': form,
        'title': f'Edit Product: {product.name}',
        'button_label': 'Save Changes',
        'product': product,
    })


@login_required
def product_delete(request, id):
    product = get_object_or_404(Product, id=id, vendor=request.user)

    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Product "{product_name}" has been deleted successfully!')
        return redirect('products:list')

    return render(request, 'products/confirm_delete.html', {'product': product})


@login_required
def product_detail(request, id):
    product = get_object_or_404(Product, id=id, vendor=request.user)
    return render(request, 'products/detail.html', {'product': product})
