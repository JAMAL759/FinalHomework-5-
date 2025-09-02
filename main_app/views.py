from django.shortcuts import render,redirect
from.models import Cars
from django.utils.dateparse import parse_date
from django.contrib.auth.models import User # this is the user model we use to log in
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse

# Create your views here.
def page1(request):
    students = ['Ali' , 'Mohammad' , 'Malak' , 'Maryam']
    cars =   Cars.objects.all()

 
    print(cars)

    return render(request , 'page1.html' , {"cars":cars}) 

def Crate_Car(request):

        #     {% comment %} name = models.CharField()
        # Amount = models.IntegerField()
        # car_ready = models.BooleanField(default=False)
        # created_at = models.DateTimeField(auto_now=True)
        # DateTimeField = models.DateTimeField() {% endcomment %}
  
 

    cars =  Cars(name = request.POST['name'] , Amount = request.POST['Amount'] , car_ready = request.POST['car_ready']  , DateTimeField =  request.POST['DateTimeField'])
    cars.save()
    print(request.POST)

    return redirect('/car/home')


def delete_Car(request, id) :
    print(id)
    car = Cars.objects.get(id=id)
    car.delete()
    return redirect('/car/')


def update_Car(request, id) :
    print(id)
    car = Cars.objects.get(id=id)
    car.name = request.POST['name']
    car.Amount = request.POST['Amount'] 
    car.car_ready = request.POST['car_ready']
    car.DateTimeField = request.POST['DateTimeField']
    car.save()
    return redirect('/car/')





class SignUpView(CreateView):
    model = User
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = 'sign-up.html'
  
    
    