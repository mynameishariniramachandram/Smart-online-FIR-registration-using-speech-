from django.shortcuts import render, redirect, get_object_or_404
from .models import FIRCase, AADHAR_DATASET

# -----------------------------
# Public Views
# -----------------------------
def public_login(request):
    if request.method == 'POST':
        aadhar = request.POST['aadhar']
        if aadhar in AADHAR_DATASET:
            request.session['aadhar'] = aadhar
            request.session['user_data'] = AADHAR_DATASET[aadhar]
            return redirect('public_dashboard')
        return render(request, 'public_login.html', {'error': 'Invalid Aadhar'})
    return render(request, 'public_login.html')


def public_dashboard(request):
    if 'aadhar' not in request.session:
        return redirect('public_login')
    return render(request, 'public_dashboard.html')


def submit_fir(request):
    if request.method == 'POST':
        aadhar = request.session.get('aadhar')
        if not aadhar:
            return redirect('public_login')

        user = AADHAR_DATASET[aadhar]
        text = request.POST['complaint_text']
        text_lower = text.lower()

        # Detect case type
        if 'theft' in text_lower or 'stolen' in text_lower:
            case_type = 'theft'
        elif 'robbery' in text_lower:
            case_type = 'robbery'
        elif 'domestic' in text_lower or 'violence' in text_lower:
            case_type = 'domestic_violence'
        elif 'harassment' in text_lower or 'eve teasing' in text_lower:
            case_type = 'harassment'
        else:
            case_type = 'criminal'

        FIRCase.objects.create(
            aadhar_number=aadhar,
            complainant_name=user['name'],
            phone=user['phone'],
            complaint_text=text,
            case_type=case_type,
            city=user['city']
        )

        return redirect('success')

    return redirect('public_dashboard')


def success(request):
    return render(request, 'success.html')


# -----------------------------
# Police Views
# -----------------------------
# Fake Police Login Data
POLICE_USERS = {
    "acp": {"password": "1234", "station": "Hyderabad City Police"},
    "inspector": {"password": "1234", "station": "Cyberabad Police"},
    "si": {"password": "1234", "station": "Secunderabad Police"},
}


def police_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        if username in POLICE_USERS and POLICE_USERS[username]["password"] == password:
            request.session["police"] = username
            request.session["station"] = POLICE_USERS[username]["station"]
            return redirect("police_dashboard")

        return render(request, "police_login.html", {"error": "Invalid Login"})

    return render(request, "police_login.html")


def police_dashboard(request):
    if "police" not in request.session:
        return redirect("police_login")

    # Show only cases from the officer's station city
    station = request.session.get("station")
    if "Hyderabad" in station:
        cases = FIRCase.objects.filter(city__icontains="Hyderabad").order_by("-date")
    elif "Cyberabad" in station:
        cases = FIRCase.objects.filter(city__icontains="Gachibowli").order_by("-date")
    elif "Secunderabad" in station:
        cases = FIRCase.objects.filter(city__icontains="Secunderabad").order_by("-date")
    else:
        cases = FIRCase.objects.all().order_by("-date")

    return render(request, "police_dashboard.html", {
        "cases": cases,
        "station": station,
        "officer": request.session["police"]
    })


def assign_case(request, case_id):
    if request.method == "POST":
        case = get_object_or_404(FIRCase, id=case_id)
        case.status = "Assigned"
        case.assigned_police = request.POST.get("police_name", "Hyderabad Police")
        case.save()
    return redirect("police_dashboard")


# -----------------------------
# Admin Views
# -----------------------------
def admin_dashboard(request):
    cases = FIRCase.objects.all()
    return render(request, 'admin_dashboard.html', {'cases': cases})