from django.shortcuts import render, redirect, get_object_or_404
from .models import Place
from .forms import ReviewForm
from django.views.decorators.http import require_POST

# ... existing views ...

@require_POST
def add_review(request, place_slug):
    place = get_object_or_404(Place, slug=place_slug)
    form = ReviewForm(request.POST, request.FILES)
    if form.is_valid():
        review = form.save(commit=False)
        review.place = place
        review.save()
    return redirect(request.META.get('HTTP_REFERER', '/'))
