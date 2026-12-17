from django.contrib import messages
from django.db.models import Avg
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404

from .forms import TaskForm
from .models import Task, Category


def index(request):
    """Bosh sahifa: ro'yxat, qidiruv va filtr."""
    tasks = Task.objects.all()

    # URL so'rovdan (masalan: ?q=kitob&category=2) qidiruv so'zi va kategoriyani oladi
    q = request.GET.get("q", "")
    category_id = request.GET.get("category", "")

    # Qidiruv so'zi bo'lsa, sarlavha bo'yicha (katta-kichik harf farqsiz) filtrlaydi
    if q:
        tasks = tasks.filter(title__icontains=q)

    # Kategoriya tanlangan bo'lsa, faqat shu kategoriyadagi vazifalarni qoldiradi
    if category_id:
        tasks = tasks.filter(category_id=category_id)

    # Shablonga uzatiladigan ma'lumotlar lug'ati
    context = {
        "tasks": tasks,
        "categories": Category.objects.all(),
        "q": q,
        "category_id": category_id,
    }
    return render(request, "todo/index.html", context)


def detail(request, pk):
    """Bitta yozuvni to'liq ko'rsatish."""
    # pk (primary key / id) bo'yicha vazifani topadi, topilmasa 404 xato qaytaradi
    task = get_object_or_404(Task, pk=pk)
    return render(request, "todo/detail.html", {"task": task})


def create(request):
    """Yangi yozuv qo'shish."""
    if request.method == "POST":
        # Foydalanuvchi yuborgan ma'lumotlar asosida formani to'ldiradi
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            # Bir martalik xabarnoma qo'shadi (shablondagi {% for message in messages %} da ko'rinadi)
            messages.success(request, "Vazifa qo'shildi!")
            return redirect("index")
    else:
        # GET so'rovda bo'sh forma yaratadi
        form = TaskForm()
    return render(request, "todo/form.html", {"form": form, "title": "Yangi vazifa"})


def update(request, pk):
    """Mavjud yozuvni tahrirlash."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        # instance=task — yangi yozuv yaratmasdan, aynan shu mavjud yozuvni yangilaydi
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "O'zgarishlar saqlandi!")
            return redirect("detail", pk=task.pk)
    else:
        # Tahrirlash oynasini ochganda eski qiymatlarni formaga yuklab beradi
        form = TaskForm(instance=task)
    return render(request, "todo/form.html", {"form": form, "title": "Tahrirlash"})


def delete(request, pk):
    """Yozuvni o'chirish (faqat POST so'rov bilan)."""
    task = get_object_or_404(Task, pk=pk)
    # GET orqali tasodifiy o'chirilib ketmasligi uchun faqat POST so'rovda o'chiradi
    if request.method == "POST":
        task.delete()
        messages.success(request, "Vazifa o'chirildi!")
    return redirect("index")


def toggle(request, pk):
    """Ha/Yo'q holatini almashtirish."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        # True ni False, False ni True ga teskari aylantiradi
        task.is_done = not task.is_done
        task.save()
    return redirect("index")


def stats(request):
    """Statistika JSON formatda (JavaScript fetch orqali oladi)."""
    data = {
        "total": Task.objects.count(),
        "active": Task.objects.filter(is_done=True).count(),
        # Barcha vazifalarning o'rtacha priority qiymati; bazada yozuv bo'lmasa None qaytmasligi uchun "or 0" berilgan
        "extra": round(Task.objects.aggregate(result=Avg("priority"))["result"] or 0, 1),
    }
    return JsonResponse(data)