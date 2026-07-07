from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import UploadedFile
from .forms import FileUploadForm

# @login_required
def dashboard(request):
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.save(commit=False)
            uploaded_file.user = request.user
            uploaded_file.name = request.FILES['file'].name  # Save file name
            uploaded_file.save()
            return redirect('dashboard')  # Refresh page after upload

    else:
        form = FileUploadForm()

    # Fetch recent files for the logged-in user
    recent_files = UploadedFile.objects.filter(user=request.user).order_by('-upload_date')
    
    return render(request, 'collab/dashboard.html', {
        'form': form,
        'recent_files': recent_files
    })
