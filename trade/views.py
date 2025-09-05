# core/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
import random

User = get_user_model()  # default user model


# ------------------------------
# Static Pages
# ------------------------------
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def blogs(request):
    return render(request, 'blogs.html')

def partner(request):
    return render(request, 'partner.html')


# ------------------------------
# Authentication Views
# ------------------------------
def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check if a user with this email exists
        try:
            user_obj = User.objects.get(username=email)
        except User.DoesNotExist:
            messages.error(request, 'User not found. Please register first.')
            return redirect('register')

        # Authenticate user
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Incorrect password. Try again.')

    return render(request, 'login.html')


def register_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')  # optional
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if User.objects.filter(username=email).exists():
            messages.error(request, "User already exists. Try logging in.")
            return redirect('register')

        if password != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('register')

        user = User.objects.create_user(username=email, password=password)
        user.first_name = name
        user.save()

        messages.success(request, "Registration successful! You can now log in.")
        return redirect('login')

    return render(request, "register.html")


# ------------------------------
# OTP Email Views
# ------------------------------
def send_otp(request):
    if request.method == "POST":
        email = request.POST.get("email")
        otp = random.randint(100000, 999999)

        # Save OTP and email in session
        request.session["otp"] = str(otp)
        request.session["email"] = email

        # Send OTP email
        subject = "Your OTP Code"
        message = f"Your One Time Password (OTP) is {otp}"
        from_email = "your_email@gmail.com"  # Must match EMAIL_HOST_USER
        send_mail(subject, message, from_email, [email])

        return redirect("verify_otp")

    return render(request, "send_otp.html")


def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        saved_otp = request.session.get("otp")

        if entered_otp == saved_otp:
            email = request.session.get("email")
            # Clear OTP from session
            request.session.pop("otp", None)
            request.session.pop("email", None)
            return render(request, "otp_success.html", {"email": email})
        else:
            return render(request, "verify_otp.html", {"error": "Invalid OTP. Try again."})

    return render(request, "verify_otp.html")


# ------------------------------
# Newsletter Subscription
# ------------------------------
def subscribe(request):
    if request.method == "POST":
        email = request.POST.get("email")
        if email:
            # Send subscription email
            send_mail(
                subject="Thank you for subscribing!",
                message="You have successfully subscribed to our newsletter.",
                from_email="your_email@gmail.com",
                recipient_list=[email],
                fail_silently=False,
            )
            messages.success(request, f"A subscription email has been sent to {email}!")

        # Redirect back to previous page
        return redirect(request.META.get('HTTP_REFERER', '/'))
