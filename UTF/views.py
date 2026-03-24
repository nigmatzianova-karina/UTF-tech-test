from django.db.models import Prefetch
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

from UTF.models import Food, FoodCategory, FoodListSerializer


def index(request):
    return HttpResponse("Привет! Это первая страница моего приложения.")


@api_view(["GET"])
def get_food(request):
    prefetch_published_food = Prefetch(
        'food',
        queryset=Food.objects.filter(is_publish=True)
    )
    food_categories = FoodCategory.objects.prefetch_related(prefetch_published_food).order_by("id").all()
    serializer = FoodListSerializer(food_categories, many=True)
    return Response(serializer.data)
