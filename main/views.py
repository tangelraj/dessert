from django.shortcuts import render
import random
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User

otp_storage = {}
OTP_STORAGE = {"ysrsunilraj@gmail.com": "123456"}

def login_request(request):
    if request.method == "POST":
        email = request.POST.get("email")
        otp = str(random.randint(100000, 999999))  # 6-digit OTP
        otp_storage[email] = otp  # store OTP for verification

        # Send OTP to email
        send_mail(
            "Your Login OTP",
            f"Your OTP is: {otp}",
            settings.EMAIL_HOST_USER,
            [email],
        )
        request.session["email"] = adonaielevators@gmail.com  # store user email in session
        return redirect("verify_otp")

    return render(request, "index.html")



def send_otp(request):
    if request.method == "POST":
        email = request.POST.get("email")
        if not email:
            messages.error(request, "Please enter your email")
            return redirect("index")  # Or wherever your login modal is

        # Generate 6-digit OTP
        otp = str(random.randint(100000, 999999))

        # Save OTP and email in session
        request.session['otp'] = otp
        request.session['email'] = email

        # Send OTP to email
        subject = "Your Dessert House OTP"
        message = f"Your OTP for login is {otp}. It will expire in 5 minutes."
        from_email = "your_email@gmail.com"
        recipient_list = [email]

        try:
            send_mail(subject, message, from_email, recipient_list)
            messages.success(request, f"OTP sent to {email}")
            return redirect("verify_otp")
        except Exception as e:
            messages.error(request, f"Failed to send OTP: {str(e)}")
            return redirect("index")

    return redirect("index")

def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        session_otp = request.session.get("otp")
        email = request.session.get("email")

        if entered_otp == session_otp:
            
            messages.success(request, "OTP verified! You are logged in.")
            return redirect("index")
        else:
            messages.error(request, "Invalid OTP")
            return redirect("verify_otp")
    return render(request, "verify_otp.html")
        

def index(request):
    return render(request, 'index.html')

def aboutus(request):
    return render(request, 'aboutus.html')

def all_desserts(request):
    return render(request, 'all.html')

def blog(request):
    return render(request, 'blog.html')

def browni(request):
    return render(request, 'browni.html')

def contact(request):
    return render(request, 'contact.html')

def cup(request):
    return render(request, 'cup.html')

def faq(request):
    return render(request, 'faq.html')

def jar(request):
    return render(request, 'jar.html')

def order(request):
    return render(request, 'order.html')

def pastry(request):
    return render(request, 'pastry.html')

def policy(request):
    return render(request, 'policy.html')

def refund(request):
    return render(request, 'refund.html')

def tarts(request):
    return render(request, 'tarts.html')

def tea(request):
    return render(request, 'tea.html')

def terms(request):
    return render(request, 'terms.html')

