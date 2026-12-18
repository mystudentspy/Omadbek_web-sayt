from django.urls import path
from .views import (
    HomeView,
    MahsulotView, DetailMahsulotView, CreateMahsulotView, DeleteMahsulotView, UpdateMahsulotView,
    SotuvchiView, DetailSotuvchiView, CreateSotuvchiView, DeleteSotuvchiView, UpdateSotuvchiView,
    OluvchiView, DetailOluvchiView, CreateOluvchiView, DeleteOluvchiView, UpdateOluvchiView ,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('mahsulotlar/', MahsulotView.as_view(), name='mahsulotlar'),
    path('mahsulotlar/<int:pk>/', DetailMahsulotView.as_view(), name='detail_mahsulot'),
    path('mahsulotlar/create/', CreateMahsulotView.as_view(), name='create_mahsulot'),
    path('mahsulotlar/<int:pk>/delete/', DeleteMahsulotView.as_view(), name='delete_mahsulot'),
    path('mahsulotlar/<int:pk>/update/', UpdateMahsulotView.as_view(), name='update_mahsulot'),
    path('sotuvchilar/', SotuvchiView.as_view(), name='sotuvchilar'),
    path('sotuvchilar/<int:pk>/', DetailSotuvchiView.as_view(), name='detail_sotuvchi'),
    path('sotuvchilar/create/', CreateSotuvchiView.as_view(), name='create_sotuvchi'),
    path('sotuvchilar/<int:pk>/delete/', DeleteSotuvchiView.as_view(), name='delete_sotuvchi'),
    path('sotuvchilar/<int:pk>/update/', UpdateSotuvchiView.as_view(), name='update_sotuvchi'),
    path('oluvchilar/', OluvchiView.as_view(), name='oluvchilar'),
    path('oluvchilar/<int:pk>/', DetailOluvchiView.as_view(), name='detail_oluvchi'),
    path('oluvchilar/create/', CreateOluvchiView.as_view(), name='create_oluvchi'),
    path('oluvchilar/<int:pk>/delete/', DeleteOluvchiView.as_view(), name='delete_oluvchi'),
    path('oluvchilar/<int:pk>/update/', UpdateOluvchiView.as_view(), name='update_oluvchi'),
]