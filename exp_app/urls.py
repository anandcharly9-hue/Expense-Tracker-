from django.urls import path
from . import views

urlpatterns = [

    path('', views.index, name='index'),

    path('register/', views.register, name='register'),

    path('login/', views.user_login, name='login'),

    path('welcome/', views.welcome, name='welcome'),

    path('add-income/', views.add_income, name='add_income'),

    path('add-category/', views.add_category, name='add_category'),

    path('add-expense/', views.add_expense, name='add_expense'),

    path('expenses/', views.expenses, name='expenses'),

    path('logout/', views.user_logout, name='logout'),
    
    path(
    'edit-expense/<int:expense_id>/',
    views.edit_expense,
    name='edit_expense'
),

path(
    'delete-expense/<int:expense_id>/',
    views.delete_expense,
    name='delete_expense'
),

]