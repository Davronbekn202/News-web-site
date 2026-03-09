from django.shortcuts import render,redirect,get_object_or_404
from .models import Lite
from .forms import Postform
# Create your views here.
def home(request):
    info = Lite.objects.all()
    taking = {
        'news':info
    }
    return render(request,'main.html',taking)


# CREATE
def create(request):
    if request.method == "POST":
        form = Postform(request.POST, request.FILES)  # important
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = Postform()

    return render(request, 'create/make_new.html', {'form': form})
# UPDATE
def update(request, id):
    post = get_object_or_404(Lite, id=id)

    if request.method == "POST":
        form = Postform(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = Postform(instance=post)

    return render(request, "create/make_new.html", {"form": form})


# DELETE
def delete(request, id):
    post = get_object_or_404(Lite, id=id)

    if request.method == "POST":
        post.delete()
        return redirect('home')

    return render(request, "delete/remove.html", {"post": post})
