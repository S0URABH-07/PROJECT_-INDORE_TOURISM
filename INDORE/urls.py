"""
URL configuration for INDORE project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from Indoretourism import views
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path("admin/", admin.site.urls),
    path('',views.indore),
    path('add_review/<slug:place_slug>/', views.add_review, name='add_review'),
    path('add_photo/<slug:place_slug>/', views.add_photo, name='add_photo'),
    path('places.html',views.places,name='places'),
    path('spiritual.html',views.spiritual,name='spiritual'),
    path('annpurna.html',views.annpurna,name='annpurna'),
    path('badaganpati.html',views.badaganpati,name='badaganpati'),
    path('khajrana.html',views.khajrana,name='khajrana'),
    path('pitreshwar.html',views.pitreshwar,name='pitreshwar'),
    path('ranjit.html',views.ranjit,name='ranjit'),
    path('kankeshwari.html',views.kankeshwari,name='kankeshwari'),
    path('kanchmandir.html',views.kanchmandir,name='kanchmandir'),
    path('iskcon.html',views.iskcon,name='iskcon'),
    path('gomatgiri.html',views.gomatgiri,name='gomatgiri'),
    path('bijasan.html',views.bijasan,name='bijasan'),
    path('24avtar.html',views.avtar24,name='avtar24'),
    path('vaishnav.html',views.vaishnav,name='vaishnav'),
    # places
    path('rajwada.html',views.rajwada,name='rajwada'),
    path('jaamgate.html',views.jaamgate,name='jaamgate'),
    path('laalbagh.html',views.laalbagh,name='laalbagh'),
    path('ralamandal.html',views.ralamandal,name='ralamandal'),
    path('patalpani.html',views.patalpani,name='patalpani'),
    path('sarafa.html',views.sarafa,name='sarafa'),
    path('chhappan.html',views.chhappan,name='chhappan'),
    path('phoenix.html',views.phoenix,name='phoenix'),
    path('centralmall.html',views.centralmall,name='centralmall'),
    path('c21.html',views.c21,name='c21'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
