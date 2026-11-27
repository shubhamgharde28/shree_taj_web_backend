from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'properties', views.PropertyViewSet)
router.register(r'townships', views.TownshipViewSet)
router.register(r'plots', views.PlotViewSet)
router.register(r'inquiries', views.InquiryViewSet)
router.register(r'property-views', views.PropertyViewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]