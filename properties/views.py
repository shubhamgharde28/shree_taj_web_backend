from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Property, Township, Plot, Inquiry, PropertyView
from .serializers import (
    PropertySerializer, TownshipSerializer, PlotSerializer,
    InquirySerializer, PropertyViewSerializer
)


class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['type', 'status', 'location', 'is_featured', 'is_premium']

    def get_queryset(self):
        queryset = Property.objects.all()
        search = self.request.query_params.get('search', None)
        price_min = self.request.query_params.get('price_min', None)
        price_max = self.request.query_params.get('price_max', None)

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(location__icontains=search)
            )

        if price_min:
            queryset = queryset.filter(price__gte=price_min)
        if price_max:
            queryset = queryset.filter(price__lte=price_max)

        return queryset.order_by('-created_at')

    @action(detail=True, methods=['post'])
    def track_view(self, request, pk=None):
        property_obj = self.get_object()
        anonymous_user_id = request.data.get('anonymous_user_id')
        user = request.user if request.user.is_authenticated else None

        PropertyView.objects.create(
            property=property_obj,
            anonymous_user_id=anonymous_user_id,
            user=user
        )

        # Increment view count
        property_obj.views_count += 1
        property_obj.save()

        return Response({'status': 'view tracked'})


class TownshipViewSet(viewsets.ModelViewSet):
    queryset = Township.objects.all()
    serializer_class = TownshipSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['project_status', 'is_featured', 'is_premium']

    def get_queryset(self):
        queryset = Township.objects.all()
        search = self.request.query_params.get('search', None)
        price_min = self.request.query_params.get('price_min', None)
        price_max = self.request.query_params.get('price_max', None)

        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search) |
                Q(location__icontains=search)
            )

        if price_min:
            queryset = queryset.filter(price_range_min__gte=price_min)
        if price_max:
            queryset = queryset.filter(price_range_max__lte=price_max)

        return queryset.order_by('-created_at')


class PlotViewSet(viewsets.ModelViewSet):
    queryset = Plot.objects.all()
    serializer_class = PlotSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['township', 'plot_category', 'status', 'is_corner_plot', 'is_park_facing', 'is_main_road_facing']

    def get_queryset(self):
        queryset = Plot.objects.select_related('township')
        return queryset.order_by('plot_number')


class InquiryViewSet(viewsets.ModelViewSet):
    queryset = Inquiry.objects.all()
    serializer_class = InquirySerializer
    permission_classes = [AllowAny]  # Allow anonymous submissions
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['inquiry_type', 'lead_status', 'assigned_to']

    def get_queryset(self):
        queryset = Inquiry.objects.select_related('property', 'township', 'plot', 'assigned_to')
        return queryset.order_by('-created_at')

    def perform_create(self, serializer):
        inquiry = serializer.save()

        # Increment inquiry count on related property/township
        if inquiry.property:
            inquiry.property.inquiries_count += 1
            inquiry.property.save()
        elif inquiry.township:
            inquiry.township.inquiries_count += 1
            inquiry.township.save()


class PropertyViewViewSet(viewsets.ModelViewSet):
    queryset = PropertyView.objects.all()
    serializer_class = PropertyViewSerializer
    permission_classes = [IsAuthenticated]
