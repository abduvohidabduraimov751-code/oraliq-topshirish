from django.urls import path

from . import views

# Ilova ichidagi barcha URL manzillar ro'yxati
urlpatterns = [
    # Bosh sahifa (masalan: /): vazifalar ro'yxati, qidiruv va filtr
    path("", views.index, name="index"),

    # Bitta vazifaning batafsil sahifasi (masalan: /3/), pk — vazifa ID raqami
    path("<int:pk>/", views.detail, name="detail"),

    # Yangi vazifa qo'shish sahifasi (masalan: /add/)
    path("add/", views.create, name="create"),

    # Mavjud vazifani tahrirlash sahifasi (masalan: /3/edit/)
    path("<int:pk>/edit/", views.update, name="update"),

    # Vazifani o'chirish manzili (masalan: /3/delete/)
    path("<int:pk>/delete/", views.delete, name="delete"),

    # Vazifaning bajarilgan/bajarilmagan holatini o'zgartirish (masalan: /3/toggle/)
    path("<int:pk>/toggle/", views.toggle, name="toggle"),

    # Statistika ma'lumotlarini JSON ko'rinishda qaytaruvchi manzil (/api/stats/)
    path("api/stats/", views.stats, name="stats"),
]