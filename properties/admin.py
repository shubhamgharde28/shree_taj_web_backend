from django.contrib import admin
from django.utils.html import format_html
from .forms import PropertyAdminForm, TownshipAdminForm, PlotAdminForm, InquiryAdminForm
from .models import Property, Township, Plot, Inquiry, PropertyView, PropertyImage, TownshipImage


class PropertyImageInline(admin.TabularInline):
    """Inline admin for adding/editing property images"""
    model = PropertyImage
    fields = ['image', 'caption', 'is_featured', 'display_order', 'preview']
    readonly_fields = ['preview', 'uploaded_at']
    extra = 3  # Allow adding 3 images at once
    ordering = ['display_order']
    
    def preview(self, obj):
        """Display image preview in admin"""
        if obj.image:
            return format_html(
                '<img src="{}" width="100" height="100" style="border-radius: 5px;" />',
                obj.image.url
            )
        return "No image"
    preview.short_description = "Preview"


class TownshipImageInline(admin.TabularInline):
    """Inline admin for adding/editing township images"""
    model = TownshipImage
    fields = ['image', 'caption', 'is_featured', 'display_order', 'preview']
    readonly_fields = ['preview', 'uploaded_at']
    extra = 3  # Allow adding 3 images at once
    ordering = ['display_order']
    
    def preview(self, obj):
        """Display image preview in admin"""
        if obj.image:
            return format_html(
                '<img src="{}" width="100" height="100" style="border-radius: 5px;" />',
                obj.image.url
            )
        return "No image"
    preview.short_description = "Preview"


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    form = PropertyAdminForm
    list_display = ['title', 'type', 'price', 'location', 'status', 'is_featured', 'created_at', 'image_count']
    list_filter = ['type', 'status', 'is_featured', 'is_premium', 'created_at']
    search_fields = ['title', 'location', 'description']
    ordering = ['-created_at']
    readonly_fields = ['views_count', 'inquiries_count', 'created_at', 'updated_at']
    inlines = [PropertyImageInline]
    
    def image_count(self, obj):
        """Display count of uploaded images"""
        count = obj.image_uploads.count()
        return format_html(
            '<span style="background-color: #417690; color: white; padding: 3px 8px; border-radius: 3px;">{} images</span>',
            count
        )
    image_count.short_description = "Images"


@admin.register(Township)
class TownshipAdmin(admin.ModelAdmin):
    form = TownshipAdminForm
    list_display = ['name', 'location', 'project_status', 'is_featured', 'created_at', 'image_count']
    list_filter = ['project_status', 'is_featured', 'is_premium', 'created_at']
    search_fields = ['name', 'location', 'description']
    ordering = ['-created_at']
    readonly_fields = ['views_count', 'inquiries_count', 'created_at', 'updated_at']
    inlines = [TownshipImageInline]
    
    def image_count(self, obj):
        """Display count of uploaded images"""
        count = obj.image_uploads.count()
        return format_html(
            '<span style="background-color: #417690; color: white; padding: 3px 8px; border-radius: 3px;">{} images</span>',
            count
        )
    image_count.short_description = "Images"


@admin.register(Plot)
class PlotAdmin(admin.ModelAdmin):
    form = PlotAdminForm
    list_display = ['plot_number', 'township', 'plot_category', 'area_sqft', 'total_price', 'status']
    list_filter = ['plot_category', 'status', 'is_corner_plot', 'is_park_facing', 'township']
    search_fields = ['plot_number', 'township__name', 'customer_name']
    ordering = ['township', 'plot_number']
    readonly_fields = ['views_count', 'inquiries_count', 'created_at', 'updated_at']


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    form = InquiryAdminForm
    list_display = ['name', 'phone', 'inquiry_type', 'lead_status', 'created_at']
    list_filter = ['inquiry_type', 'lead_status', 'assigned_to', 'created_at']
    search_fields = ['name', 'email', 'phone', 'message']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(PropertyView)
class PropertyViewAdmin(admin.ModelAdmin):
    list_display = ['property', 'user', 'anonymous_user_id', 'viewed_at']
    list_filter = ['viewed_at']
    search_fields = ['property__title', 'user__username', 'anonymous_user_id']
    ordering = ['-viewed_at']


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ['property', 'caption', 'is_featured', 'display_order', 'uploaded_at', 'preview']
    list_filter = ['is_featured', 'uploaded_at', 'property']
    search_fields = ['property__title', 'caption']
    ordering = ['-uploaded_at']
    readonly_fields = ['uploaded_at', 'preview']
    
    def preview(self, obj):
        """Display image preview in admin"""
        if obj.image:
            return format_html(
                '<img src="{}" width="300" height="300" style="border-radius: 5px; max-width: 100%;" />',
                obj.image.url
            )
        return "No image"
    preview.short_description = "Image Preview"


@admin.register(TownshipImage)
class TownshipImageAdmin(admin.ModelAdmin):
    list_display = ['township', 'caption', 'is_featured', 'display_order', 'uploaded_at', 'preview']
    list_filter = ['is_featured', 'uploaded_at', 'township']
    search_fields = ['township__name', 'caption']
    ordering = ['-uploaded_at']
    readonly_fields = ['uploaded_at', 'preview']
    
    def preview(self, obj):
        """Display image preview in admin"""
        if obj.image:
            return format_html(
                '<img src="{}" width="300" height="300" style="border-radius: 5px; max-width: 100%;" />',
                obj.image.url
            )
        return "No image"
    preview.short_description = "Image Preview"
