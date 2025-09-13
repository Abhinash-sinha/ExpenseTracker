from django.shortcuts import render, redirect, get_object_or_404
from .models import Expense
from .forms import ExpenseForm
import datetime

def index(request):
    expenses = Expense.objects.all().order_by('-date')
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('tracker:index')

    return render(request, 'tracker/index.html', {
        'expenses': expenses,
        'form': form,
        'total_expenses': sum(e.amount for e in expenses),
        'top_category': expenses[0].category if expenses else "N/A",
        'todays_spending': sum(e.amount for e in expenses if e.date == datetime.date.today())
    })

def add_expense(request):
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('tracker:index')
    return render(request, 'tracker/add.html', {'form': form})

def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect('tracker:index')
    return render(request, 'tracker/edit.html', {'form': form})

def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        expense.delete()
        return redirect('tracker:index')
    return redirect('tracker:index')

def categories(request):
    expenses = Expense.objects.all()
    totals = {}

    for e in expenses:
        if e.category not in totals:
            totals[e.category] = 0
        totals[e.category] += e.amount

    return render(request, 'tracker/categories.html', {'totals': totals})

