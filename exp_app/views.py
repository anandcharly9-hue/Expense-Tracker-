
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Sum

from .models import Expense, Category, Income
from .forms import ExpenseForm, IncomeForm, CategoryForm


# ----------------------------------
# HOME PAGE
# ----------------------------------
def index(request):
    return render(request, 'index.html')


# ----------------------------------
# USER REGISTRATION
# ----------------------------------
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Registration successful! Please log in.'
            )
            return redirect('login')

        messages.error(
            request,
            'Please correct the errors in the registration form.'
        )
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


# ----------------------------------
# USER LOGIN
# ----------------------------------
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('welcome')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


# ----------------------------------
# DASHBOARD
# ----------------------------------
@login_required
def welcome(request):
    user = request.user

    total_income = (
        Income.objects.filter(user=user)
        .aggregate(total=Sum('amount'))['total'] or 0
    )

    total_expense = (
        Expense.objects.filter(user=user)
        .aggregate(total=Sum('amount'))['total'] or 0
    )

    balance = total_income - total_expense

    recent_expenses = Expense.objects.filter(
        user=user
    ).order_by('-id')[:5]

    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
        'recent_expenses': recent_expenses,
    }

    return render(request, 'welcome.html', context)


# ----------------------------------
# ADD INCOME
# ----------------------------------
@login_required
def add_income(request):
    if request.method == 'POST':
        form = IncomeForm(request.POST)

        if form.is_valid():
            income = form.save(commit=False)
            income.user = request.user
            income.save()

            messages.success(request, 'Income added successfully!')
            return redirect('welcome')

        messages.error(request, 'Please correct the errors in the form.')
    else:
        form = IncomeForm()

    return render(request, 'add_income.html', {'form': form})


# ----------------------------------
# ADD CATEGORY
# ----------------------------------
@login_required
def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)

        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()

            messages.success(request, 'Category added successfully!')
            return redirect('add_category')

        messages.error(request, 'Please correct the errors in the form.')
    else:
        form = CategoryForm()

    return render(request, 'add_category.html', {'form': form})


# ----------------------------------
# ADD EXPENSE
# ----------------------------------
@login_required
def add_expense(request):
    categories = Category.objects.filter(user=request.user)

    if not categories.exists():
        messages.warning(
            request,
            'Please add a category before adding an expense.'
        )
        return redirect('add_category')

    if request.method == 'POST':
        form = ExpenseForm(request.POST)
    else:
        form = ExpenseForm()

    if 'category' in form.fields:
        form.fields['category'].queryset = categories

    if request.method == 'POST':
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()

            messages.success(request, 'Expense added successfully!')
            return redirect('welcome')

        messages.error(request, 'Please correct the errors in the form.')

    return render(request, 'add_expense.html', {'form': form})


# ----------------------------------
# VIEW TRANSACTIONS / EXPENSES
# ----------------------------------
@login_required
def expenses(request):
    expense_list = Expense.objects.filter(
        user=request.user
    ).select_related('category').order_by('-id')

    context = {
        'expenses': expense_list,
        'expense_list': expense_list,
    }

    return render(request, 'expenses.html', context)


# ----------------------------------
# EDIT EXPENSE
# ----------------------------------
@login_required
def edit_expense(request, expense_id):
    expense = get_object_or_404(
        Expense,
        id=expense_id,
        user=request.user
    )

    form = ExpenseForm(
        request.POST or None,
        instance=expense
    )

    categories = Category.objects.filter(user=request.user)

    if 'category' in form.fields:
        form.fields['category'].queryset = categories

    if request.method == 'POST':
        if form.is_valid():
            updated_expense = form.save(commit=False)
            updated_expense.user = request.user
            updated_expense.save()

            messages.success(request, 'Expense updated successfully!')
            return redirect('expenses')

        messages.error(request, 'Please correct the errors in the form.')

    return render(
        request,
        'exp_app/edit_expense.html',
        {'form': form, 'expense': expense}
    )


# ----------------------------------
# DELETE EXPENSE
# ----------------------------------
@login_required
def delete_expense(request, expense_id):
    expense = get_object_or_404(
        Expense,
        id=expense_id,
        user=request.user
    )

    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')

    return redirect('expenses')


# ----------------------------------
# USER LOGOUT
# ----------------------------------
@login_required
def user_logout(request):
    logout(request)
    messages.success(request, 'You have logged out successfully.')
    return redirect('index')
