from django.contrib import admin
from .models import Product, Variation, ReviewRating, ProductGallery
import admin_thumbnails
@admin_thumbnails.thumbnail('image')
class ProductGalleryInline(admin.TabularInline):
  model = ProductGallery
  extra = 1


class ProductAdmin(admin.ModelAdmin):
  list_display = ('product_name', 'slug', 'price', 'stock', 'is_available', 'category' ,'created_date', 'modified_date')
  list_display_links = ('product_name', 'slug')
  readonly_fields = ('created_date', 'modified_date')
  prepopulated_fields = {'slug' : ('product_name',)}
  inlines = [ProductGalleryInline]

class VariationAdmin(admin.ModelAdmin):
  list_display = ('product', 'variation_category', 'variation_values', 'is_active', 'created_date')
  readonly_fields = ('created_date',)
  list_editable = ('is_active',)
  list_filter = ('product', 'variation_category', 'variation_values', 'is_active', 'created_date')

@admin_thumbnails.thumbnail('image')
class ProductGalleryAdmin(admin.ModelAdmin):
  list_display = ('image_thumbnail', 'product')

admin.site.register(Product, ProductAdmin)
admin.site.register(Variation, VariationAdmin)
admin.site.register(ReviewRating)
admin.site.register(ProductGallery, ProductGalleryAdmin)