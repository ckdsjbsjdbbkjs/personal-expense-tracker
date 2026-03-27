from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from tracker_app.models import Tracker
# Create your views here.
def read(request):
    tasks = Tracker.objects.all();
    print(tasks)
    
    return render(request, "index.html", {'Data' : tasks})

def add(request):
    if request.method == "POST":
        print("hey i love you")
        category = request.POST.get('category')
        amount = request.POST.get('amount')
        item = request.POST.get('item')
        date = request.POST.get('updated_at')
        
        Tracker.objects.create(
            category=category,
            amount=amount,
            item = item,
            updated_at = date 
        )
        
    # tasks = Tracker.objects.all()
    return redirect('read')

def delete(request, id):
    if request.method == 'POST':
        task = Tracker.objects.get(id = id)
        task.delete()
        return redirect('read')
        
def update(request, id):
    task = get_object_or_404(Tracker, id=id)
    
    if request.method == "POST":
        task.category = request.POST.get('category')
        task.amount = request.POST.get('amount')
        task.item = request.POST.get('item')
        task.date = request.POST.get('updated_at')
        task.save()
        
        return redirect('read')
    return render(request, "update.html", {'task': task})
        