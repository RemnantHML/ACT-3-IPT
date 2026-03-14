from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    TextRecord.objects.create(text="Hello from database!")
    return HttpResponse("Record added successfully!")

def show_records(request):
    records = TextRecord.objects.all()

    output = ""
    for r in records:
        output += r.text + "<br>"

    return HttpResponse(output)