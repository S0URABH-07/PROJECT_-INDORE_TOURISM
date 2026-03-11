from django import template
from Indoretourism.models import Place, Review, PlacePhoto
from Indoretourism.forms import ReviewForm, PhotoForm

register = template.Library()

@register.inclusion_tag('Indoretourism/partials/reviews.html', takes_context=True)
def show_reviews(context, place_slug):
    request = context['request']
    place, created = Place.objects.get_or_create(slug=place_slug, defaults={'name': place_slug.replace('-', ' ').title()})
    reviews = place.reviews.all().order_by('-created_at')
    form = ReviewForm()
    return {
        'place': place,
        'reviews': reviews,
        'form': form,
        'request': request,
    }

@register.inclusion_tag('Indoretourism/partials/photos.html', takes_context=True)
def show_photos(context, place_slug):
    request = context['request']
    place, created = Place.objects.get_or_create(slug=place_slug, defaults={'name': place_slug.replace('-', ' ').title()})
    photos = place.photos.all().order_by('-uploaded_at')
    form = PhotoForm()
    return {
        'place': place,
        'photos': photos,
        'form': form,
        'request': request,
    }
