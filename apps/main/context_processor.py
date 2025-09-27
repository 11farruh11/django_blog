from .models import Category
# from .models import FAQ


def get_categories(request):
    categories = Category.objects.all()
    return {"categories": categories}




