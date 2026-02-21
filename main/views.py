from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>привіт мене звати Ілля мені 15, граю на кларнеті.</h1>")