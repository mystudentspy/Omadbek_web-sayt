from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .forms import OluvchiForm, SotuvchiForm, MahsulotForm
from magazin.models import Oluvchi, Sotuvchi, Mahsulot


class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


class MahsulotView(View):
    def get(self, request):
        search = request.GET.get('search', '')

        if search:
            mahsulotlar = Mahsulot.objects.filter(
                Q(nom__icontains=search) |
                Q(rang__icontains=search)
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
        mahsulot = get_object_or_404(Mahsulot, pk=pk)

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
                Q(familya__icontains=search) |
                Q(email__icontains=search)
            )
        else:
            sotuvchilar = Sotuvchi.objects.all()

        return render(
            request,
            'sotuvchilar/sotuvchilar.html',
            {
                "sotuvchilar": sotuvchilar,
                "search": search,
            }
        )



class DetailSotuvchiView(View):
    def get(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)

        mahsulotlar = Mahsulot.objects.filter(
            sotuvchi=sotuvchi
        ).select_related('oluvchi')

        return render(
            request,
            'sotuvchilar/detail_sotuvchi.html',
            {
                "sotuvchi": sotuvchi,
                "mahsulotlar": mahsulotlar,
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
        oluvchi = get_object_or_404(Oluvchi, pk=pk)

        mahsulotlar = Mahsulot.objects.filter(
            oluvchi=oluvchi
        ).select_related('sotuvchi')

        return render(
            request,
            'oluvchilar/detail_oluvchi.html',
            {
                "oluvchi": oluvchi,
                "mahsulotlar": mahsulotlar,
            }
        )


class CreateOluvchiView(View):
    def get(self, request):
        form = OluvchiForm()
        return render(
            request,
            'oluvchilar/create_oluvchi.html',
            {
                "form": form,
            }
        )
    def post(self, request):
        form = OluvchiForm(request.POST, request.FILES)
        print(form.is_valid())
        if form.is_valid():
            form.save()
            return redirect('oluvchilar')


class CreateSotuvchiView(View):
    def get(self, request):
        form = SotuvchiForm()
        return render(
            request,
            'sotuvchilar/create_sotuvchi.html',
            {
                "form": form,
            }
        )

    def post(self, request):
        form = SotuvchiForm(request.POST, request.FILES)
        print(form.is_valid())

        if form.is_valid():
            form.save()
            return redirect('sotuvchilar')

class CreateMahsulotView(View):
    def get(self, request):
        form = MahsulotForm()
        return render(
            request,
            'mahsulotlar/create_mahsulot.html',
            {
                'form': form,
            }
        )

    def post(self, request):
        form = MahsulotForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("mahsulotlar")
