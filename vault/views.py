from django.shortcuts import render, redirect, get_object_or_404
from .models import Password
from .forms import PasswordForm

def index(request):
    """Homepage — show all saved passwords"""
    passwords = Password.objects.all().order_by('-created_at')
    return render(request, 'vault/index.html', {'passwords': passwords})

def add_password(request):
    """Add a new password"""
    if request.method == 'POST':
        form = PasswordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')       # go back to homepage after saving
    else:
        form = PasswordForm()
    return render(request, 'vault/add.html', {'form': form})

def delete_password(request, pk):
    """Delete a password by its ID"""
    entry = get_object_or_404(Password, pk=pk)
    entry.delete()
    return redirect('index')