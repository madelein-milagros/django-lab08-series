from django.urls import path
from . import views

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('serie/', views.SerieListCreateView.as_view()),
    path('serie/<int:pk>/', views.SerieRetrieveUpdateDestroyView.as_view()),
]