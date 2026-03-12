from django.shortcuts import render,redirect
from django.views import View
from users.forms import AddemployeeForm
from users.models import Employee
class Home(View):
    def get(self, request):
        return render(request, "home.html")
class Addbooks(View):
    def post(self, request):
        print(request.POST)
        print(request.FILES)
        form_instance = AddemployeeForm(request.POST,request.FILES)
        if (form_instance.is_valid()):
            form_instance.save()
            # data=form_instance.cleaned_data
            # print(data)
            # t=data['title']
            # a=data['author']
            # p=data['price']
            # pa=data['pages']
            # l=data['language']
            # b=Book.objects.create(title=t,author=a,price=p,language=l,pages=pa)
            # b.save()
            return redirect('Viewemployee')
    def get(self, request):

       form_instance = AddemployeeForm()
       context={'form': form_instance}
       return render(request, "Addemployee.html",context)

class Viewbooks(View):
    def get(self, request):
        b=Employee.objects.all()
        context={'employee':b}
        return render(request, "Viewemployee.html",context)

# Create your views here.
