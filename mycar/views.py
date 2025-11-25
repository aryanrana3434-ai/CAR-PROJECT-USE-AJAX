from django.views import View
from django.shortcuts import render
from django.http import JsonResponse
from .models import Brand, ModelCar, Variant


class CarBrandView(View):
    def get(self, request):
        brands = Brand.objects.all()
        return render(request, "index.html", {"brands": brands})


class LoadModelsView(View):
    def get(self, request):
        brand_id = request.GET.get("brand_id")
        models = ModelCar.objects.filter(brand_id=brand_id).values("id", "name")
        return JsonResponse(list(models), safe=False)


class LoadVariantsView(View):
    def get(self, request):
        model_id = request.GET.get("model_id")
        variants = Variant.objects.filter(model_id=model_id).values("id", "name")
        return JsonResponse(list(variants), safe=False)
