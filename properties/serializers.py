from rest_framework import serializers
from .models import Property, Township, Plot, Inquiry, PropertyView, PropertyImage, TownshipImage


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['id', 'image', 'caption', 'is_featured', 'display_order', 'uploaded_at']
        read_only_fields = ['uploaded_at']


class PropertySerializer(serializers.ModelSerializer):
    image_uploads = PropertyImageSerializer(many=True, read_only=True)
    images = serializers.SerializerMethodField()
    featured_image = serializers.SerializerMethodField()
    
    class Meta:
        model = Property
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'views_count', 'inquiries_count']
    
    def get_images(self, obj):
        request = self.context.get('request')
        uploaded_images = obj.image_uploads.order_by('display_order', '-uploaded_at')
        if uploaded_images.exists():
            urls = []
            for image in uploaded_images:
                if not image.image:
                    continue
                image_url = image.image.url
                if request is not None:
                    image_url = request.build_absolute_uri(image_url)
                urls.append(image_url)
            return urls
        return [request.build_absolute_uri(url) if request is not None and url and url.startswith('/') else url for url in (obj.images or [])]
    
    def get_featured_image(self, obj):
        """Get the featured image or first uploaded image"""
        featured = obj.image_uploads.filter(is_featured=True).first()
        if featured:
            return PropertyImageSerializer(featured).data
        first_image = obj.image_uploads.first()
        if first_image:
            return PropertyImageSerializer(first_image).data
        return None


class TownshipImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = TownshipImage
        fields = ['id', 'image', 'caption', 'is_featured', 'display_order', 'uploaded_at']
        read_only_fields = ['uploaded_at']


class TownshipSerializer(serializers.ModelSerializer):
    image_uploads = TownshipImageSerializer(many=True, read_only=True)
    images = serializers.SerializerMethodField()
    featured_image = serializers.SerializerMethodField()
    
    class Meta:
        model = Township
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'views_count', 'inquiries_count']
    
    def get_images(self, obj):
        request = self.context.get('request')
        uploaded_images = obj.image_uploads.order_by('display_order', '-uploaded_at')
        if uploaded_images.exists():
            urls = []
            for image in uploaded_images:
                if not image.image:
                    continue
                image_url = image.image.url
                if request is not None:
                    image_url = request.build_absolute_uri(image_url)
                urls.append(image_url)
            return urls
        return [request.build_absolute_uri(url) if request is not None and url and url.startswith('/') else url for url in (obj.images or [])]
    
    def get_featured_image(self, obj):
        """Get the featured image or first uploaded image"""
        featured = obj.image_uploads.filter(is_featured=True).first()
        if featured:
            return TownshipImageSerializer(featured).data
        first_image = obj.image_uploads.first()
        if first_image:
            return TownshipImageSerializer(first_image).data
        return None


class PlotSerializer(serializers.ModelSerializer):
    township_name = serializers.CharField(source='township.name', read_only=True)
    township_location = serializers.CharField(source='township.location', read_only=True)

    class Meta:
        model = Plot
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'views_count', 'inquiries_count']


class InquirySerializer(serializers.ModelSerializer):
    property_title = serializers.CharField(source='property.title', read_only=True)
    property_location = serializers.CharField(source='property.location', read_only=True)
    township_name = serializers.CharField(source='township.name', read_only=True)
    township_location = serializers.CharField(source='township.location', read_only=True)
    plot_number = serializers.CharField(source='plot.plot_number', read_only=True)

    class Meta:
        model = Inquiry
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class PropertyViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyView
        fields = '__all__'
        read_only_fields = ['viewed_at']