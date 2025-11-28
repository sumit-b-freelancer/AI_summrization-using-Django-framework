from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
import json
import os
from .services.ai_handler import AIHandler
from .services.document_parser import DocumentParser
from .models import User

# Initialize AI Handler
ai_handler = AIHandler()

def index(request):
    """Render the main summarizer page"""
    # Check if user is logged in
    if 'user_id' not in request.session:
        return redirect('login')
    return render(request, 'summarizer/index.html')

def login_view(request):
    """Render the login page"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            user = User.objects.get(email=email)
            if check_password(password, user.password):
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('home')
            else:
                messages.error(request, 'Invalid email or password')
        except User.DoesNotExist:
            messages.error(request, 'Invalid email or password')
    
    return render(request, 'summarizer/login.html')

def signup_view(request):
    """Render the signup page"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        # Validation
        if not username or not email or not password:
            messages.error(request, 'All fields are required')
            return render(request, 'summarizer/signup.html')
        
        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return render(request, 'summarizer/signup.html')
        
        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters')
            return render(request, 'summarizer/signup.html')
        
        # Check if user already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return render(request, 'summarizer/signup.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return render(request, 'summarizer/signup.html')
        
        # Create user
        try:
            user = User(
                username=username,
                email=email,
                password=make_password(password)
            )
            user.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
        except Exception as e:
            messages.error(request, 'Error creating account. Please try again.')
    
    return render(request, 'summarizer/signup.html')

def logout_view(request):
    """Logout user"""
    request.session.flush()
    return redirect('login')

@csrf_exempt
def summarize_text(request):
    """Summarize plain text input"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text = data.get('text', '')
            
            if not text:
                return JsonResponse({'error': 'No text provided'}, status=400)
            
            # Summarize the text with improved accuracy
            summary = ai_handler.summarize_text(text)
            
            return JsonResponse({'summary': summary})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)

@csrf_exempt
def summarize_file(request):
    """Summarize uploaded file (PDF or DOCX)"""
    if request.method == 'POST':
        try:
            # Check if file is present in request
            if 'file' not in request.FILES:
                return JsonResponse({'error': 'No file provided'}, status=400)
            
            uploaded_file = request.FILES['file']
            
            # Save file temporarily
            file_path = os.path.join(settings.MEDIA_ROOT, uploaded_file.name)
            with open(file_path, 'wb+') as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)
            
            # Parse document
            text = DocumentParser.parse_document(file_path)
            
            # Clean up temporary file
            os.remove(file_path)
            
            # Summarize the text with improved accuracy
            summary = ai_handler.summarize_text(text)
            
            return JsonResponse({'summary': summary})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)