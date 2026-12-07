
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .forms import UserRegisterForm, WeightEntryForm, UserUpdateForm
from .models import WeightEntry, CustomUser
import json
from decimal import Decimal, ROUND_HALF_UP








@login_required
def dashboard_view(request):


    if request.method == 'POST':

        form = WeightEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user

            try:
                entry.save()
                messages.success(request, 'Weight entry successfully saved!')
            except Exception as e:

                messages.error(request, 'Error saving entry: You may have already logged weight for this date.')


            return redirect('dashboard')
    else:

        form = WeightEntryForm()

    last_entry = WeightEntry.objects.filter(user=request.user).order_by('-date').first()

    current_weight = last_entry.weight if last_entry else None
    last_weight_date = last_entry.date if last_entry else None

    current_bmi, bmi_category = calculate_bmi(current_weight, request.user.height)


    chart_labels, chart_data, weight_entries = get_chart_data_for_user(request.user)

    context = {
        'username': request.user.username,
        'form': form,
        'weight_entries': weight_entries,
        'chart_labels': json.dumps(chart_labels),
        'chart_data': json.dumps(chart_data),
        'user_height_cm': float(request.user.height) if request.user.height else 0,
        'last_weight_entry': {
            'weight': current_weight,
            'date': last_weight_date
        },
        'user_bmi': current_bmi,
        'bmi_category': bmi_category,
    }
    return render(request, 'dashboard.html', context)





def register_view(request):
    """
    Handles user registration using the custom form.
    """
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()

            login(request, user)
            messages.success(request, f'Account created for {user.username}!')
            return redirect('dashboard')
        else:

            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"Error in {field}: {error}")
    else:
        form = UserRegisterForm()

    context = {
        'form': form,
        'page_title': 'Register Account'
    }
    return render(request, 'register.html', context)


def get_chart_data_for_user(user):

    weight_entries = WeightEntry.objects.filter(user=user).order_by('date')

    chart_labels = []
    chart_data = []

    for entry in weight_entries:
        chart_labels.append(entry.date.strftime("%b %d, %Y"))
        chart_data.append(float(entry.weight))

    table_entries = WeightEntry.objects.filter(user=user).order_by('-date')

    return chart_labels, chart_data, table_entries



@login_required
def entries_list_view(request):
    """
    Renders a page showing all weight entries for the logged-in user.
    """
    if request.method == 'POST':
        form = WeightEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            try:

                entry.save()
                messages.success(request, 'New entry successfully logged')
            except:
                messages.succes(request, 'Error: You may have already logged weight for this date')
            return redirect('entries_list')
    else:
        form = WeightEntryForm()

    all_entries = WeightEntry.objects.filter(user=request.user).order_by('-date')

    context = {
        'weight_entries': all_entries,
        'form': form,
        'page_title': 'All Weight Entries'
    }
    return render(request, 'entries_list.html', context)



def calculate_bmi(weight_kg, height_cm):
    """
    Calculates BMI (Body Mass Index).
    Formula: weight (kg) / (height (m) * height (m))
    """
    if not weight_kg or not height_cm or height_cm == 0:
        return None, None

    try:

        height_m = height_cm / Decimal(100)


        bmi = weight_kg / (height_m * height_m)


        bmi = bmi.quantize(Decimal('.1'), rounding=ROUND_HALF_UP)


        if bmi < Decimal('18.5'):
            category = "Underweight"
        elif bmi < Decimal('25'):
            category = "Healthy weight"
        elif bmi < Decimal('30'):
            category = "Overweight"
        else:
            category = "Obese"

        return bmi, category

    except Exception:
        return None, None


@login_required
def update_informations_view(request):

    if request.method == 'POST':

        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your personal information was successfully updated!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Error updating information. Please check the fields below.')
    else:

        form = UserUpdateForm(instance=request.user)

    context = {
        'form': form,
        'page_title': 'Update Personal Informations'
    }
    return render(request, 'informations.html', context)


@login_required
@require_http_methods(["POST"])
def delete_entry_view(request, entry_id):
    """
    Handles POST request to delete a specific weight entry.
    """

    entry = get_object_or_404(WeightEntry, pk=entry_id)


    if entry.user != request.user:
        messages.error(request, "You are not authorized to delete this entry.")
        return redirect('entries_list')


    entry.delete()

    messages.success(request, f"Entry for {entry.date.strftime('%B %d, %Y')} was successfully deleted.")

    
    return redirect('entries_list')



