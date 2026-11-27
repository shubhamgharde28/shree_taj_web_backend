from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Property(models.Model):
    PROPERTY_TYPES = [
        ('flat', 'Flat'),
        ('commercial', 'Commercial'),
        ('duplex', 'Duplex'),
        ('land', 'Land'),
        ('villa', 'Villa'),
    ]

    FURNISHED_STATUS = [
        ('furnished', 'Furnished'),
        ('semi_furnished', 'Semi Furnished'),
        ('unfurnished', 'Unfurnished'),
    ]

    POSSESSION_STATUS = [
        ('ready_to_move', 'Ready to Move'),
        ('under_construction', 'Under Construction'),
        ('new_launch', 'New Launch'),
    ]

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('sold', 'Sold'),
        ('pending', 'Pending'),
        ('draft', 'Draft'),
        ('archived', 'Archived'),
    ]

    # Basic Info
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=200)
    description = models.TextField(blank=True, null=True)

    # Pricing
    price = models.DecimalField(max_digits=12, decimal_places=2)
    price_per_sqft = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    # Location
    location = models.CharField(max_length=200)
    address = models.TextField(blank=True, null=True)
    coordinates = models.CharField(max_length=100, blank=True, null=True)

    # Property Details
    type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    bedrooms = models.IntegerField(blank=True, null=True)
    bathrooms = models.IntegerField(blank=True, null=True)
    area_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    carpet_area = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    built_up_area = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    floor_number = models.IntegerField(blank=True, null=True)
    total_floors = models.IntegerField(blank=True, null=True)
    parking_spaces = models.IntegerField(blank=True, null=True)
    furnished_status = models.CharField(max_length=20, choices=FURNISHED_STATUS, blank=True, null=True)
    possession_status = models.CharField(max_length=20, choices=POSSESSION_STATUS, blank=True, null=True)

    # Images and Media
    images = models.JSONField(default=list)  # Array of image URLs
    floor_plan_images = models.JSONField(default=list)  # Array of floor plan URLs

    # Features
    amenities = models.JSONField(default=list)  # Array of amenity strings
    nearby_facilities = models.JSONField(default=list)  # Array of facility strings

    # Status and Visibility
    is_featured = models.BooleanField(default=False)
    is_premium = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    # SEO
    seo_title = models.CharField(max_length=200, blank=True, null=True)
    seo_description = models.TextField(blank=True, null=True)

    # Analytics
    views_count = models.IntegerField(default=0)
    inquiries_count = models.IntegerField(default=0)

    # Metadata
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Township(models.Model):
    PROJECT_STATUS = [
        ('planning', 'Planning'),
        ('approved', 'Approved'),
        ('construction', 'Construction'),
        ('ready', 'Ready'),
        ('completed', 'Completed'),
    ]

    # Basic Info
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=200)
    description = models.TextField(blank=True, null=True)
    detailed_description = models.TextField(blank=True, null=True)
    tagline = models.CharField(max_length=300, blank=True, null=True)

    # Location
    location = models.CharField(max_length=200)
    address = models.TextField(blank=True, null=True)
    coordinates = models.CharField(max_length=100, blank=True, null=True)

    # Project Details
    total_area_acres = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    total_plots = models.IntegerField(blank=True, null=True)
    available_plots = models.IntegerField(blank=True, null=True)
    sold_plots = models.IntegerField(blank=True, null=True)

    # Pricing Range
    price_range_min = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    price_range_max = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    price_per_sqft_min = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    price_per_sqft_max = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    # Media
    images = models.JSONField(default=list)
    master_plan_image = models.URLField(blank=True, null=True)
    brochure_url = models.URLField(blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)

    # Features
    amenities = models.JSONField(default=list)
    nearby_facilities = models.JSONField(default=list)
    unique_features = models.JSONField(default=list)

    # Project Info
    developer_name = models.CharField(max_length=200, blank=True, null=True)
    project_status = models.CharField(max_length=20, choices=PROJECT_STATUS, default='planning')
    possession_date = models.DateField(blank=True, null=True)
    approval_numbers = models.JSONField(default=list)

    # Status and Visibility
    is_featured = models.BooleanField(default=False)
    is_premium = models.BooleanField(default=False)
    launch_date = models.DateField(blank=True, null=True)

    # SEO
    seo_title = models.CharField(max_length=200, blank=True, null=True)
    seo_description = models.TextField(blank=True, null=True)

    # Analytics
    views_count = models.IntegerField(default=0)
    inquiries_count = models.IntegerField(default=0)

    # Metadata
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Plot(models.Model):
    PLOT_CATEGORIES = [
        ('residential', 'Residential'),
        ('commercial', 'Commercial'),
        ('mixed_use', 'Mixed Use'),
    ]

    SHAPES = [
        ('rectangle', 'Rectangle'),
        ('square', 'Square'),
        ('irregular', 'Irregular'),
    ]

    FACING_CHOICES = [
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west', 'West'),
        ('northeast', 'North East'),
        ('northwest', 'North West'),
        ('southeast', 'South East'),
        ('southwest', 'South West'),
    ]

    STATUS_CHOICES = [
        ('available', 'Available'),
        ('blocked', 'Blocked'),
        ('booked', 'Booked'),
        ('sold', 'Sold'),
        ('hold', 'Hold'),
        ('reserved', 'Reserved'),
    ]

    # Relationships
    township = models.ForeignKey(Township, on_delete=models.CASCADE, related_name='plots')

    # Plot Details
    plot_number = models.CharField(max_length=50)
    plot_category = models.CharField(max_length=20, choices=PLOT_CATEGORIES)
    area_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    area_gunta = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    dimensions = models.CharField(max_length=100, blank=True, null=True)
    shape = models.CharField(max_length=20, choices=SHAPES, default='rectangle')
    facing = models.CharField(max_length=20, choices=FACING_CHOICES, default='north')

    # Pricing
    base_price = models.DecimalField(max_digits=12, decimal_places=2)
    price_per_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    corner_charges = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    development_charges = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    maintenance_charges = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=12, decimal_places=2)

    # Location within township
    block_name = models.CharField(max_length=100, blank=True, null=True)
    sector = models.CharField(max_length=100, blank=True, null=True)
    row_number = models.IntegerField(blank=True, null=True)
    column_number = models.IntegerField(blank=True, null=True)
    coordinates_x = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)
    coordinates_y = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)

    # Features
    is_corner_plot = models.BooleanField(default=False)
    is_park_facing = models.BooleanField(default=False)
    is_main_road_facing = models.BooleanField(default=False)
    special_features = models.JSONField(default=list)

    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    booking_date = models.DateField(blank=True, null=True)
    sold_date = models.DateField(blank=True, null=True)
    registration_date = models.DateField(blank=True, null=True)

    # Customer Info (when booked/sold)
    customer_name = models.CharField(max_length=200, blank=True, null=True)
    customer_phone = models.CharField(max_length=20, blank=True, null=True)
    customer_email = models.EmailField(blank=True, null=True)
    agreement_number = models.CharField(max_length=100, blank=True, null=True)
    receipt_numbers = models.JSONField(default=list)
    documents = models.JSONField(default=list)

    # Analytics
    views_count = models.IntegerField(default=0)
    inquiries_count = models.IntegerField(default=0)

    # Metadata
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['plot_number']
        unique_together = ['township', 'plot_number']

    def __str__(self):
        return f"{self.township.name} - Plot {self.plot_number}"


class Inquiry(models.Model):
    INQUIRY_TYPES = [
        ('general', 'General Inquiry'),
        ('site_visit', 'Site Visit'),
        ('price_inquiry', 'Price Inquiry'),
        ('documentation', 'Documentation'),
        ('booking_interest', 'Booking Interest'),
    ]

    LEAD_STATUS = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('qualified', 'Qualified'),
        ('interested', 'Interested'),
        ('negotiating', 'Negotiating'),
        ('closed_won', 'Closed Won'),
        ('closed_lost', 'Closed Lost'),
    ]

    PREFERRED_CONTACT = [
        ('phone', 'Phone'),
        ('email', 'Email'),
        ('whatsapp', 'WhatsApp'),
    ]

    # Relationships
    property = models.ForeignKey(Property, on_delete=models.SET_NULL, blank=True, null=True)
    township = models.ForeignKey(Township, on_delete=models.SET_NULL, blank=True, null=True)
    plot = models.ForeignKey(Plot, on_delete=models.SET_NULL, blank=True, null=True)

    # Contact Info
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True, null=True)
    occupation = models.CharField(max_length=100, blank=True, null=True)

    # Inquiry Details
    inquiry_type = models.CharField(max_length=20, choices=INQUIRY_TYPES, default='general')
    message = models.TextField(blank=True, null=True)
    preferred_contact_method = models.CharField(max_length=20, choices=PREFERRED_CONTACT, default='phone')
    preferred_contact_time = models.CharField(max_length=50, blank=True, null=True)

    # Requirements
    budget_range = models.CharField(max_length=100, blank=True, null=True)
    timeline = models.CharField(max_length=100, blank=True, null=True)

    # Lead Management
    lead_status = models.CharField(max_length=20, choices=LEAD_STATUS, default='new')
    lead_score = models.IntegerField(default=0)
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True, related_name='assigned_inquiries')

    # Follow-up
    follow_up_date = models.DateField(blank=True, null=True)
    next_action = models.TextField(blank=True, null=True)
    call_attempts = models.IntegerField(default=0)
    last_contacted = models.DateTimeField(blank=True, null=True)
    conversion_probability = models.IntegerField(default=0)

    # Tracking
    source = models.CharField(max_length=100, default='website')
    utm_source = models.CharField(max_length=100, blank=True, null=True)
    utm_medium = models.CharField(max_length=100, blank=True, null=True)
    utm_campaign = models.CharField(max_length=100, blank=True, null=True)

    # Additional Info
    notes = models.JSONField(default=list)
    tags = models.JSONField(default=list)

    # Metadata
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.inquiry_type}"


class PropertyImage(models.Model):
    """Model for storing property images"""
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='image_uploads')
    image = models.ImageField(upload_to='properties/%Y/%m/%d/')
    caption = models.CharField(max_length=200, blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_order', '-uploaded_at']

    def __str__(self):
        return f"{self.property.title} - Image {self.id}"


class TownshipImage(models.Model):
    """Model for storing township images"""
    township = models.ForeignKey(Township, on_delete=models.CASCADE, related_name='image_uploads')
    image = models.ImageField(upload_to='townships/%Y/%m/%d/')
    caption = models.CharField(max_length=200, blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_order', '-uploaded_at']

    def __str__(self):
        return f"{self.township.name} - Image {self.id}"


class PropertyView(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    anonymous_user_id = models.CharField(max_length=100, blank=True, null=True)  # For anonymous users
    user = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    viewed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-viewed_at']
