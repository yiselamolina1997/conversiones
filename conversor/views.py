from django.shortcuts import render
from .forms import BinaryForm

def index(request):
    result = None
    if request.method == 'POST':
        form = BinaryForm(request.POST)
        if form.is_valid():
            binary = form.cleaned_data['binary_number']
            decimal = int(binary, 2)
            octal = oct(decimal)[2:]
            hexa = hex(decimal)[2:].upper()
            result = {'decimal': decimal, 'octal': octal, 'hexadecimal': hexa}
        else:
            result = 'error'
    else:
        form = BinaryForm()
    return render(request, 'conversor/index.html', {'form': form, 'result': result})
