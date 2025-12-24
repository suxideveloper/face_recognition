from django.shortcuts import render
from django.shortcuts import render,redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.contrib import messages
from django.utils import timezone
from datetime import date, datetime, time, timedelta
from django.db.models import Count, Q
from django.views.decorators.csrf import csrf_exempt
from .models import Employee, Attendance
from .import face_utils
import json




def home(request):
    total_employees = Employee.objects.filter(is_active=True).count()
    today = date.today()
    today_attendance = Attendance.objects.filter(date=today).count()

    checked_in_today = Attendance.objects.filter(
        date = today,
        check_in_time__isnull = False
    ).count()

    check_out_today = Attendance.objects.filter(
        date=today,
        check_out_time__isnull = False
    ).count()

    recent_attendance = Attendance.objects.select_related('employee').order_by(
        '-date', '-check_in_time'
    )[:10]

    not_checked_int = total_employees - checked_in_today

    context = {
        'total_employees': total_employees,
        'today_attendance': today_attendance,
        'checked_in_today': checked_in_today,
        'checked_out_today': check_out_today,
        'recent_attendance': recent_attendance,
        'today':today,
    }

    return render(request, 'home.html', context)