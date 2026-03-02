from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def home_page(request):
    form = ContactForm();
    return render(request, 'orbita/orbita.html', {'form': form})

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Форма успешно отправлена!')
            return redirect('home_page')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = ContactForm()
    context={
        'form':form
    }
    return render(request, 'orbita/form.html', context)