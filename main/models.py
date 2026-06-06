from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    full_name = models.CharField("ФИО", max_length=150)
    phone = models.CharField("Телефон", max_length=17)
    email = models.EmailField("Email")

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профили"

    def __str__(self):
        return self.full_name


class Room(models.Model):
    name = models.CharField("Название", max_length=100)
    capacity = models.PositiveIntegerField("Вместимость")
    description = models.TextField("Описание", blank=True)

    class Meta:
        verbose_name = "Помещение"
        verbose_name_plural = "Помещения"

    def __str__(self):
        return f"{self.name} ({self.capacity} мест)"


class BookingRequest(models.Model):
    STATUS_NEW = "new"
    STATUS_APPROVED = "approved"
    STATUS_FINISHED = "finished"

    STATUS_CHOICES = [
        (STATUS_NEW, "Новая"),
        (STATUS_APPROVED, "Мероприятие назначено"),
        (STATUS_FINISHED, "Мероприятие завершено"),
    ]

    PAYMENT_CHOICES = [
        ("cash", "Наличные"),
        ("card", "Банковская карта"),
        ("transfer", "Безналичный расчет"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, verbose_name="Помещение")
    conference_date = models.DateField("Дата конференции")
    start_time = models.TimeField("Время начала")
    payment_method = models.CharField("Способ оплаты", max_length=20, choices=PAYMENT_CHOICES)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username}: {self.room.name} на {self.conference_date}"


class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    text = models.TextField("Текст отзыва")
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Отзыв {self.user.username} от {self.created_at:%d.%m.%Y}"
