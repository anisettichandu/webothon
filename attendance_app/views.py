from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student, Attendance
import json
from datetime import datetime

# -----------------------
# HTML Page
# -----------------------
def home(request):
    return render(request, 'home.html')


# -----------------------
# API: Add Student
# -----------------------
@csrf_exempt
def api_add_student(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            name = data.get("name")
            roll = data.get("roll")
            batch = data.get("batch")

            if not (name and roll and batch):
                return JsonResponse({"error": "Missing fields"}, status=400)

            # Prevent duplicate roll numbers
            student, created = Student.objects.get_or_create(
                roll=roll,
                defaults={"name": name, "batch": batch}
            )

            if created:
                return JsonResponse({"message": "Student added successfully!"})
            else:
                return JsonResponse({"message": "Student with this roll already exists"}, status=400)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    # If GET (or any other method), return error instead of None
    return JsonResponse({"error": "Use POST request only"}, status=400)


# -----------------------
# API: Get Student List
# -----------------------
def api_get_students(request):
    students = list(Student.objects.values())
    return JsonResponse({"students": students})


# -----------------------
# API: Mark Attendance
# -----------------------
@csrf_exempt
def api_mark_attendance(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            roll = data.get("roll")
            status = data.get("status")
            date_str = data.get("date")

            if not (roll and status and date_str):
                return JsonResponse({"error": "Missing fields"}, status=400)

            student = Student.objects.get(roll=roll)
            date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()

            Attendance.objects.create(student=student, status=status, date=date_obj)
            return JsonResponse({"message": f"{status.capitalize()} marked for {roll}"})

        except Student.DoesNotExist:
            return JsonResponse({"error": "Student not found"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Use POST request only"}, status=400)


# -----------------------
# API: Get Attendance Data
# -----------------------
def api_get_attendance(request):
    data = list(Attendance.objects.values())
    return JsonResponse({"attendance": data})
