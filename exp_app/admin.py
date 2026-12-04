from django.contrib import admin
from .models import Income, Expense, Category

# Register your models here.



@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'source',
        'amount',
        'date'
    )

    list_filter = (
        'date',
    )

    search_fields = (
        'source',
        'user__username'
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'name'
    )

    search_fields = (
        'name',
        'user__username'
    )


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'description',
        'category',
        'amount',
        'date'
    )

    list_filter = (
        'category',
        'date'
    )

    search_fields = (
        'description',
        'user__username'
    )