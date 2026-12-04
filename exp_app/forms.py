from django import forms
from .models import Expense, Income, Category


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ["category", "description", "amount"]

        widgets = {
            "category": forms.Select(attrs={
                "class": "form-select",
            }),
            "description": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter expense description",
            }),
            "amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter amount",
                "min": "0.01",
                "step": "0.01",
            }),
        }


class IncomeForm(forms.ModelForm):
    class Meta:
        model = Income
        fields = ["source", "amount"]

        widgets = {
            "source": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter income source",
            }),
            "amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Enter income amount",
                "min": "0.01",
                "step": "0.01",
            }),
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter category name",
            }),
        }