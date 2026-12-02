from re import search

from django.db.models import Q
from django.shortcuts import render
from django.views import View
from .models import Mahsulot, Sotuvchi, Oluvchi


class HomeView(View):
    def get(self, request):
        return render(
            request,
            'home.html'
        )

class MahsulotView(View):
    def get(self, request):
        search = request.GET.get('search', '')

        if search:
            mahsulotlar = Mahsulot.objects.filter(
                Q(ism__icontains=search) |
                Q(email__icontains=search)
            )
        else:
            mahsulotlar = Mahsulot.objects.all()

        return render(
            request,
            'mahsulotlar/mahsulotlar.html',
            {
                "mahsulotlar": mahsulotlar,
                "search": search,
            }
        )

class DetailMahsulotView(View):
    def get(self, request, pk):
        mahsulot = Mahsulot.objects.get(pk=pk)
        return render(
            request,
            'mahsulotlar/detail_mahsulot.html',
            {
                "mahsulot": mahsulot,
            }
        )

class SotuvchiView(View):
    def get(self, request):
        search = request.GET.get('search', '')

        if search:
            sotuvchilar = Sotuvchi.objects.filter(
                Q(ism__icontains=search) |
                Q(email__icontains=search)
            )
        else:
            sotuvchilar = Sotuvchi.objects.all()

        return render(
            request,
            'oluvchilar/oluvchilar.html',
            {
                "oluvchilar": sotuvchilar,
                "search": search,
            }
        )

class DetailSotuvchiView(View):
    def get(self, request, pk):
        sotuvchi = Mahsulot.objects.get(pk=pk)
        return render(
            request,
            'sotuvchilar/detail_sotuvchi.html',
            {
                "sotuvchi": sotuvchi,
            }
        )


class OluvchiView(View):
    def get(self, request):
        search = request.GET.get('search', '')

        if search:
            oluvchilar = Oluvchi.objects.filter(
                Q(ism__icontains=search) |
                Q(email__icontains=search)
            )
        else:
            oluvchilar = Oluvchi.objects.all()

        return render(
            request,
            'oluvchilar/oluvchilar.html',
            {
                "oluvchilar": oluvchilar,
                "search": search,
            }
        )

class DetailOluvchiView(View):
    def get(self, request, pk):
        oluvchi = Oluvchi.objects.get(pk=pk)
        return render(
            request,
            'oluvchilar/detail_oluvchi.html',
            {
                "oluvchi": oluvchi,
            }
        )
