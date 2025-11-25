from django.urls import path
from .views import CarBrandView, LoadModelsView, LoadVariantsView

urlpatterns = [
    path("", CarBrandView.as_view(), name="car_home"),
    path("load-models/", LoadModelsView.as_view(), name="load_models"),
    path("load-variants/", LoadVariantsView.as_view(), name="load_variants"),
]
