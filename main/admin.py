from django.contrib import admin

from .models import BookingRequest, Profile, Review, Room


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "full_name", "phone", "email")


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "capacity")


@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ("user", "room", "conference_date", "start_time", "payment_method", "status")
    list_filter = ("status", "payment_method")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at")
