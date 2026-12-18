from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .forms import OluvchiForm, SotuvchiForm, MahsulotForm
from .models import Oluvchi, Sotuvchi, Mahsulot

        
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

class DeleteMahsulotView(View):
    def get(self, request, pk):
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
        return render(
            request,
            'mahsulotlar/delete_mahsulot.html',
            {
                'mahsulot': mahsulot,
            }
        )
    def post(self, request, pk):
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
        mahsulot.delete()
        return redirect('mahsulotlar')

class UpdateMahsulotView(View):
    def get(self, request, pk):
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
        form = MahsulotForm(instance=mahsulot)
        return render(
            request,
            'mahsulotlar/update_mahsulot.html',
            {
                'form': form,
                'mahsulot': mahsulot,
            }
        )
    def post(self, request, pk):
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
        form = MahsulotForm(request.POST, request.FILES, instance=mahsulot)
        if form.is_valid():
            form.save()
            return redirect("mahsulotlar")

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

class DeleteSotuvchiView(View):
    def get(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        return render(
            request,
            'sotuvchilar/delete_sotuvchi.html',
            {
                'sotuvchilar': sotuvchi,
            }
        )
    def post(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        sotuvchi.delete()
        return redirect('sotuvchilar')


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

class UpdateSotuvchiView(View):
    def get(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        form = SotuvchiForm(instance=sotuvchi)
        return render(
            request,
            'sotuvchilar/update_sotuvchi.html',
            {
                'form': form,
                'sotuvchi': sotuvchi,
            }
        )
    def post(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        form = SotuvchiForm(request.POST, request.FILES, instance=sotuvchi)
        if form.is_valid():
            form.save()
            return redirect("sotuvchilar")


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

class DeleteOluvchiView(View):
    def get(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        return render(
            request,
            'oluvchilar/delete_oluvchi.html',
            {
                'oluvchi': oluvchi,
            }
        )
    def post(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        oluvchi.delete()
        return redirect('oluvchilar')

class UpdateOluvchiView(View):
    def get(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        form = OluvchiForm(instance=oluvchi)
        return render(
            request,
            'oluvchilar/update_oluvchi.html',
            {
                'form': form,
                'oluvchi': oluvchi,
            }
        )

    def post(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        form = OluvchiForm(request.POST, request.FILES, instance=oluvchi)
        if form.is_valid():
            form.save()
            return redirect("oluvchilar")
