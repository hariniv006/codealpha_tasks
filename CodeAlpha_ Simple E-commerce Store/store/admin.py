from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Category, Product, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'quantity', 'price', 'get_total']
    fields = ['product', 'quantity', 'price', 'get_total']
    
    def get_total(self, obj):
        return f"${obj.get_total():.2f}"
    get_total.short_description = 'Total'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'product_count']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    
    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = 'Number of Products'

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['product_image', 'name', 'price', 'stock', 'category', 'is_in_stock', 'created_at']
    list_filter = ['category', 'created_at', 'stock']
    search_fields = ['name', 'description', 'category__name']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['price', 'stock']
    readonly_fields = ['created_at', 'image_preview']  
    

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'description')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'stock')
        }),
        ('Product Image', {
            'fields': ('image',),  
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def product_image(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="50" height="50" style="object-fit: cover; border-radius: 4px;" />')
        return mark_safe('<span style="color: #999;">No Image</span>')
    product_image.short_description = 'Image'
    
    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="300" style="border-radius: 8px; border: 1px solid #ddd;" />')
        return "No image uploaded"
    image_preview.short_description = 'Image Preview'
    
    def is_in_stock(self, obj):
        if obj.stock > 0:
            return mark_safe(f'<span style="color: green; font-weight: bold;">✓ In Stock ({obj.stock})</span>')
        return mark_safe('<span style="color: red; font-weight: bold;">✗ Out of Stock</span>')
    is_in_stock.short_description = 'Availability'
    
    actions = ['make_in_stock', 'make_out_of_stock']
    
    def make_in_stock(self, request, queryset):
        updated = queryset.update(stock=10)
        self.message_user(request, f'{updated} products marked as in stock.')
    make_in_stock.short_description = 'Set stock to 10'
    
    def make_out_of_stock(self, request, queryset):
        updated = queryset.update(stock=0)
        self.message_user(request, f'{updated} products marked as out of stock.')
    make_out_of_stock.short_description = 'Set stock to 0'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created_at', 'status', 'total_amount', 'item_count']
    list_filter = ['status', 'created_at', 'user']
    search_fields = ['id', 'user__username', 'shipping_address', 'phone']
    readonly_fields = ['created_at', 'updated_at', 'total_amount']
    inlines = [OrderItemInline]
    fieldsets = (
        ('Order Information', {
            'fields': ('user', 'status')
        }),
        ('Payment & Shipping', {
            'fields': ('total_amount', 'shipping_address', 'phone')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def item_count(self, obj):
        return obj.items.count()
    item_count.short_description = 'Items'
    
    actions = ['mark_as_processing', 'mark_as_completed', 'mark_as_cancelled']
    
    def mark_as_processing(self, request, queryset):
        updated = queryset.update(status='processing')
        self.message_user(request, f'{updated} orders marked as processing.')
    mark_as_processing.short_description = 'Mark as Processing'
    
    def mark_as_completed(self, request, queryset):
        updated = queryset.update(status='completed')
        self.message_user(request, f'{updated} orders marked as completed.')
    mark_as_completed.short_description = 'Mark as Completed'
    
    def mark_as_cancelled(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f'{updated} orders marked as cancelled.')
    mark_as_cancelled.short_description = 'Mark as Cancelled'

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product', 'quantity', 'price', 'get_total']
    list_filter = ['order__status', 'product__category']
    search_fields = ['order__id', 'product__name']
    readonly_fields = ['get_total']
    
    def get_total(self, obj):
        return f"${obj.get_total():.2f}"
    get_total.short_description = 'Total'