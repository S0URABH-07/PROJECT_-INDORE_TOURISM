from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Place, PlacePhoto
from .forms import ReviewForm, PhotoForm


# Create your views here.
def indore(request):
    return render(request,"index.html")

def places(request):
    return render(request,"places.html")

def spiritual(request):
    return render(request,"spiritual.html")

def annpurna(request):
    return render(request,"annpurna.html")

def badaganpati(request):
    return render(request,"badaganpati.html")

def khajrana(request):
    return render(request,"khajrana.html")

def pitreshwar(request):
    return render(request,"pitreshwar.html")

def ranjit(request):
    return render(request,"ranjit.html")

def kankeshwari(request):
    return render(request,"kankeshwari.html")

def kanchmandir(request):
    return render(request,"kanchmandir.html")

def iskcon(request):
    return render(request,"iskcon.html")

def gomatgiri(request):
    return render(request,"gomatgiri.html")

def bijasan(request):
    return render(request,"bijasan.html")

def avtar24(request):
    return render(request,"24avtar.html")

def vaishnav(request):
    return render(request,"vaishnav.html")

#places
def rajwada(request):
    return render(request,"rajwada.html")

def jaamgate(request):
    return render(request,"jaamgate.html")

def laalbagh(request):
    return render(request,"laalbagh.html")

def ralamandal(request):
    return render(request,"ralamandal.html")

def patalpani(request):
    return render(request,"patalpani.html")

def sarafa(request):
    return render(request,"sarafa.html")

def chhappan(request):
    return render(request,"chhappan.html")

def phoenix(request):
    return render(request,"phoenix.html")

def centralmall(request):
    return render(request,"centralmall.html")

def c21(request):
    return render(request,"c21.html")

@require_POST
def add_review(request, place_slug):
    place = get_object_or_404(Place, slug=place_slug)
    form = ReviewForm(request.POST)
    if form.is_valid():
        review = form.save(commit=False)
        review.place = place
        review.save()
    return redirect(request.META.get('HTTP_REFERER', '/'))

@require_POST
def add_photo(request, place_slug):
    place = get_object_or_404(Place, slug=place_slug)
    form = PhotoForm(request.POST, request.FILES)
    if form.is_valid():
        photo = form.save(commit=False)
        photo.place = place
        photo.save()
    return redirect(request.META.get('HTTP_REFERER', '/'))