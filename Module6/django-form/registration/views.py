from django.shortcuts import render
from .forms import RegistrationForm
# Create your views here.

def register_student(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():

            return render(
                request, 
                'registration/results.html', 
                {'student': form.cleaned_data},
            )
    else:
        form = RegistrationForm()
    
    return render(
        request, 
        'registration/registration_form.html', 
        {'form': form},
    )