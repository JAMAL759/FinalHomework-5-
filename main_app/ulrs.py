from django.urls import path
from .import views

urlpatterns = [
    path('home/', views.page1),
    # path('welcome2/', views.welcome2)
    path('new/' , views.Crate_Car , name="create_car"),
    path('delete_car/<int:id>/' , views.delete_Car , name="delete_car" ),
    path('update_car/<int:id>/', views.update_Car , name="update_car"),
    path('auth', views.SignUpView.as_view() , name="SignUp")
]

