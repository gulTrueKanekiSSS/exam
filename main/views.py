from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingRequestForm, BookingStatusForm, RegistrationForm, ReviewForm
from .models import BookingRequest, Review, Room


def home(request):
    rooms = Room.objects.all()
    reviews = Review.objects.select_related("user")[:5]
    return render(request, "main/home.html", {"rooms": rooms, "reviews": reviews})


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Регистрация выполнена.")
            return redirect("history")
    else:
        form = RegistrationForm()
    return render(request, "main/register.html", {"form": form})


@login_required
def history(request):
    requests = BookingRequest.objects.filter(user=request.user).select_related("room")
    return render(request, "main/history.html", {"requests": requests})


@login_required
def create_booking(request):
    if request.method == "POST":
        form = BookingRequestForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            messages.success(request, "Заявка создана.")
            return redirect("history")
    else:
        form = BookingRequestForm()
    return render(request, "main/create_booking.html", {"form": form})


@login_required
def add_review(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.save()
            messages.success(request, "Отзыв добавлен.")
            return redirect("home")
    else:
        form = ReviewForm()
    return render(request, "main/add_review.html", {"form": form})


def is_admin_user(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(is_admin_user, login_url="login")
def admin_panel(request):
    if request.method == "POST":
        booking = get_object_or_404(BookingRequest, pk=request.POST.get("booking_id"))
        form = BookingStatusForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, "Статус заявки обновлен.")
        return redirect("admin_panel")

    requests = BookingRequest.objects.select_related("user", "room")
    status_form = BookingStatusForm()
    return render(
        request,
        "main/admin_panel.html",
        {"requests": requests, "status_choices": status_form.fields["status"].choices},
    )
