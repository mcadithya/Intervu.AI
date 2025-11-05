from django.urls import path
from . import views

urlpatterns = [
    path("", views.AIHome.as_view(), name="home"),
    path("delete/<str:uuid>/", views.AiDeleteView.as_view(), name="delete"),
     path('load-more/',views.LoadMoreView.as_view(), name='load_more'),
]