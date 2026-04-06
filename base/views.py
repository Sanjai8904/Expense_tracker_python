from django.db.models.functions import TruncMonth
from django.db.models import Sum
from datetime import datetime, timedelta
from expenses.models import Expense, Budget
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    user = request.user
    
    # 1. Total monthly expenses
    today = datetime.today()
    current_month_expenses = Expense.objects.filter(
        user=user, 
        date__year=today.year, 
        date__month=today.month
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    # 2. Budget limits & warnings
    try:
        budget = Budget.objects.get(user=user)
        monthly_limit = budget.monthly_limit
        budget_exceeded = current_month_expenses > monthly_limit
        budget_percentage = (current_month_expenses / monthly_limit) * 100 if monthly_limit > 0 else 0
    except Budget.DoesNotExist:
        monthly_limit = 0
        budget_exceeded = False
        budget_percentage = 0
        
    # 3. Category-wise aggregations (Current Month)
    category_data_raw = Expense.objects.filter(
        user=user,
        date__year=today.year,
        date__month=today.month
    ).values('category__name').annotate(total=Sum('amount')).order_by('-total')
    
    category_names = [item['category__name'] for item in category_data_raw]
    category_amounts = [float(item['total']) for item in category_data_raw]
    
    # 4. Monthly Trend Analysis (Last 6 Months)
    six_months_ago = today - timedelta(days=180)
    monthly_trend_raw = Expense.objects.filter(
        user=user,
        date__gte=six_months_ago
    ).annotate(month=TruncMonth('date')).values('month').annotate(total=Sum('amount')).order_by('month')
    
    trend_months = [item['month'].strftime('%b %Y') for item in monthly_trend_raw]
    trend_amounts = [float(item['total']) for item in monthly_trend_raw]
    
    import json
    context = {
        'current_month_expenses': current_month_expenses,
        'monthly_limit': monthly_limit,
        'budget_exceeded': budget_exceeded,
        'budget_percentage': min(budget_percentage, 100), # cap at 100% for progress bar
        
        # Chart data
        'category_names': json.dumps(category_names),
        'category_amounts': json.dumps(category_amounts),
        'trend_months': json.dumps(trend_months),
        'trend_amounts': json.dumps(trend_amounts),
        
        # Recent expenses
        'recent_expenses': Expense.objects.filter(user=user).order_by('-date', '-created_at')[:5]
    }
    
    return render(request, 'base/dashboard.html', context)
