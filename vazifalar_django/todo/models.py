from django.db import models


class Category(models.Model):
    """Kategoriya — vazifalarni guruhlash uchun."""
    # Kategoriya nomi (maksimum 100 belgili matn maydoni)
    name = models.CharField("Nomi", max_length=100)

    class Meta:
        # Admin panelda bitta kategoriya uchun ko'rinadigan nom
        verbose_name = "Kategoriya"
        # Admin panelda ko'plik shaklidagi nom
        verbose_name_plural = "Kategoriyalar"

    # Obyekt chop etilganda yoki admin/select maydonida uning nomi ko'rinishi uchun
    def __str__(self):
        return self.name


class Task(models.Model):
    """Vazifa — loyihaning asosiy modeli (bazadagi jadval)."""
    # ForeignKey: har bir yozuv bitta "Kategoriya"ga tegishli bo'ladi
    # on_delete=models.CASCADE — kategoriya o'chirilsa, unga tegishli vazifalar ham o'chadi
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Kategoriya")

    # Vazifa sarlavhasi (majburiy maydon, 200 belgigacha)
    title = models.CharField("Sarlavha", max_length=200)

    # Batafsil tavsif; blank=True — forma to'ldirilganda bo'sh qoldirish mumkin
    description = models.TextField("Tavsif", blank=True)

    # Muhimlik darajasi (butun son, standart qiymat 3)
    priority = models.IntegerField("Muhimlik (1-5)", default=3)

    # Tugash muddati; null=True (bazada NULL bo'lishi mumkin) va blank=True (formada bo'sh qolishi mumkin)
    deadline = models.DateField("Muddat", null=True, blank=True)

    # Vazifa bajarilgan-bajarilmaganini bildiruvchi mantiqiy maydon (standart: False)
    is_done = models.BooleanField("Bajarildimi", default=False)

    # auto_now_add=True — vazifa ilk bor yaratilganda sana va vaqt avtomatik yoziladi
    created_at = models.DateTimeField("Qo'shilgan vaqt", auto_now_add=True)

    class Meta:
        # Vazifalarni qo'shilgan vaqti bo'yicha kamayish tartibida saralaydi ("-" yangidan eskiga)
        ordering = ["-created_at"]
        verbose_name = "Vazifa"
        verbose_name_plural = "Vazifalar"

    # Vazifa obyektining matnli ko'rinishi sifatida sarlavhasini qaytaradi
    def __str__(self):
        return self.title