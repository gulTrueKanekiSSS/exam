import re

from django import forms
from django.contrib.auth.models import User

from .models import BookingRequest, Profile, Review


class RegistrationForm(forms.Form):
    username = forms.CharField(label="Логин", min_length=6)
    password = forms.CharField(label="Пароль", min_length=8, widget=forms.PasswordInput)
    full_name = forms.CharField(label="ФИО")
    phone = forms.CharField(label="Телефон")
    email = forms.EmailField(label="Email")

    def clean_username(self):
        username = self.cleaned_data["username"]
        if not re.fullmatch(r"[A-Za-z0-9]+", username):
            raise forms.ValidationError("Логин должен содержать только латинские буквы и цифры.")
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Пользователь с таким логином уже существует.")
        return username

    def clean_full_name(self):
        full_name = self.cleaned_data["full_name"]
        if not re.fullmatch(r"[А-Яа-яЁё\s-]+", full_name):
            raise forms.ValidationError("ФИО должно содержать только кириллицу, пробелы и дефис.")
        return full_name

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        if not re.fullmatch(r"8\(\d{3}\)\d{3}-\d{2}-\d{2}", phone):
            raise forms.ValidationError("Телефон должен быть в формате 8(XXX)XXX-XX-XX.")
        return phone

    def save(self):
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            password=self.cleaned_data["password"],
            email=self.cleaned_data["email"],
        )
        Profile.objects.create(
            user=user,
            full_name=self.cleaned_data["full_name"],
            phone=self.cleaned_data["phone"],
            email=self.cleaned_data["email"],
        )
        return user


class BookingRequestForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = ["room", "conference_date", "start_time", "payment_method"]
        widgets = {
            "conference_date": forms.DateInput(attrs={"type": "date"}),
            "start_time": forms.TimeInput(attrs={"type": "time"}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["text"]
        widgets = {"text": forms.Textarea(attrs={"rows": 5})}


class BookingStatusForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = ["status"]
