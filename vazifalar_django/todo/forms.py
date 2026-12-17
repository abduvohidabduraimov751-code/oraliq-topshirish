from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    """Modeldan avtomatik yasaladigan forma."""

    class Meta:
        # Qaysi model asosida forma yaratilishini ko'rsatadi
        model = Task

        # Formada ko'rinadigan va saqlanadigan maydonlar ro'yxati (created_at avtomatik bo'lgani uchun kiritilmagan)
        fields = ["category", "title", "description", "priority", "deadline", "is_done"]

        # Sana maydoni brauzerda kalendar ko'rinishida chiqadi
        widgets = {
            "deadline": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_priority(self):
        """Maydonni tekshirish (validatsiya)."""
        # Django tomonidan tozalanib, mos tipga o'tkazilgan qiymatni oladi
        value = self.cleaned_data["priority"]

        # Qiymat 1 dan kichik yoki 5 dan katta bo'lsa, validatsiya xatosi qaytaradi
        if value < 1 or value > 5:
            raise forms.ValidationError("Muhimlik 1 dan 5 gacha bo'lishi kerak")

        # Tekshiruvdan o'tgan to'g'ri qiymatni qaytaradi
        return value