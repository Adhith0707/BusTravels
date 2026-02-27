from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Bus, Booking
from .models import Booking



# ---------------- HOME ----------------
def home(request):
    return render(request, 'home.html')


# ---------------- REGISTER ----------------
def register_view(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=fullname
        )

        messages.success(request, "Registration successful")
        return redirect("login")

    return render(request, "register.html")


# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_superuser:
                return redirect('admin_dashboard')
            else:
                return redirect('user_dashboard')
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect("login")


# ---------------- ADMIN DASHBOARD ----------------
@login_required
def admin_dashboard(request):
    buses = Bus.objects.all()
    total_buses = buses.count()
    total_users = User.objects.count()
    total_bookings = Booking.objects.count()

    context = {
        'buses': buses,
        'total_buses': total_buses,
        'total_users': total_users,
        'total_bookings': total_bookings,
    }

    return render(request, 'admin.html', context)


# ---------------- USER DASHBOARD ----------------
@login_required
def user_dashboard(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-id')

    context = {
        'bookings': bookings,
        'total_bookings': bookings.count(),
    }

    return render(request, 'userdashboard.html', context)


# ---------------- CREATE BUS ----------------
@login_required
def create_bus(request):
    if request.method == "POST":
        try:
            Bus.objects.create(
                bus_name=request.POST.get('busName'),
                bus_number=request.POST.get('busNumber'),
                bus_type=request.POST.get('busType'),
                source=request.POST.get('source'),
                destination=request.POST.get('destination'),
                total_seats=request.POST.get('totalSeats'),
                available_seats=request.POST.get('availableSeats'),
                price_per_seat=request.POST.get('pricePerSeat'),
                departure_time=request.POST.get('departureTime'),
                arrival_time=request.POST.get('arrivalTime'),
                bus_image=request.FILES.get('busImage')
            )

            messages.success(request, "Bus added successfully!")
            return redirect('create_bus')

        except Exception as e:
            messages.error(request, f"Error: {e}")

    return render(request, 'create_bus.html')


# ---------------- USERS LIST ----------------
@login_required
def users_list(request):
    users = User.objects.all().order_by('-date_joined')

    context = {
        'users': users,
        'total_users': users.count()
    }

    return render(request, 'users_list.html', context)


# ---------------- VIEW BUSES ----------------
@login_required
def view_buses(request):
    buses = Bus.objects.all()
    return render(request, 'view_buses.html', {'buses': buses})


# ---------------- CREATE BOOKING ----------------
@login_required
def create_booking(request, bus_id):
    bus = get_object_or_404(Bus, id=bus_id)

    if bus.available_seats > 0:
        Booking.objects.create(
            user=request.user,
            bus=bus
        )

        bus.available_seats -= 1
        bus.save()

        return redirect('user_dashboard')

    messages.error(request, "No seats available!")
    return redirect('view_buses')


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-id')

    return render(request, 'my_bookings.html', {
        'bookings': bookings
    })