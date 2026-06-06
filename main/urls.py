from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="main/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("history/", views.history, name="history"),
    path("booking/create/", views.create_booking, name="create_booking"),
    path("review/add/", views.add_review, name="add_review"),
    path("admin-panel/", views.admin_panel, name="admin_panel"),
]
