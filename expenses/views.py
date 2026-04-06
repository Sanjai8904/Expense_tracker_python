from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Sum
from .models import Expense, Category, Budget
from .forms import ExpenseForm, CategoryForm, BudgetForm

@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user)
    categories = Category.objects.filter(user=request.user)
    
    # Filtering
    category_id = request.GET.get('category')
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    
    if category_id:
        category_id = int(category_id)
        expenses = expenses.filter(category_id=category_id)
    if date_from:
        expenses = expenses.filter(date__gte=date_from)
    if date_to:
        expenses = expenses.filter(date__lte=date_to)
        
    # Pagination
    paginator = Paginator(expenses, 10) # Show 10 expenses per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'expenses': page_obj,
        'categories': categories,
        'selected_category': category_id,
        'selected_date_from': date_from,
        'selected_date_to': date_to,
    }
    return render(request, 'expenses/expense_list.html', context)

@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST, user=request.user)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            messages.success(request, 'Expense added successfully!')
            return redirect('expense_list')
    else:
        form = ExpenseForm(user=request.user)
        
    # Also include category form for quick add
    category_form = CategoryForm()
    
    return render(request, 'expenses/expense_form.html', {
        'form': form,
        'category_form': category_form,
        'title': 'Add Expense'
    })

@login_required
def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated successfully!')
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense, user=request.user)
        
    category_form = CategoryForm()    
    return render(request, 'expenses/expense_form.html', {
        'form': form,
        'category_form': category_form,
        'title': 'Edit Expense'
    })

@login_required
def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')
        return redirect('expense_list')
    return render(request, 'expenses/expense_confirm_delete.html', {'expense': expense})

@login_required
def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, 'Category added successfully!')
        else:
            messages.error(request, 'Error adding category.')
    # Stay on the same page or go back to referrer
    return redirect(request.META.get('HTTP_REFERER', 'expense_list'))

@login_required
def set_budget(request):
    try:
        budget = Budget.objects.get(user=request.user)
    except Budget.DoesNotExist:
        budget = None
        
    if request.method == 'POST':
        form = BudgetForm(request.POST, instance=budget)
        if form.is_valid():
            budget_obj = form.save(commit=False)
            budget_obj.user = request.user
            budget_obj.save()
            messages.success(request, 'Budget updated successfully!')
            return redirect('dashboard')
    else:
        form = BudgetForm(instance=budget)
        
    return render(request, 'expenses/budget_form.html', {'form': form})
