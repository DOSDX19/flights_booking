from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login , logout
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.mail import send_mail
from Ecommerce.settings import EMAIL_HOST_USER

# Create your views here.

#LoginRequiredMixin , 

class Home(TemplateView):
    template_name="acount/index.html"



class Signup(View):

    def get(self , request):
        
        return render(request , "acount/signup.html")


    def post(self ,request):
 
        username = request.POST['username']
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        pass1 = request.POST['pass1']
        pass2 = request.POST['pass2']
        agree_terms = request.POST['agree_terms']

        if len(username) > 19:
            messages.error(request , "Error! , username must be less than 19 chars")
            return redirect("signup")

        if pass1 != pass2 :
            messages.error(request , "Error! , pass1 and pass2 didn't matched!")
            return redirect("signup")

        if User.objects.filter(username=username):
            messages.error(request , "Error! , this username already exist!")
            return redirect("signup")

        if User.objects.filter(email=email):
            messages.error(request , "Error! , this email already exist!")
            return redirect("signup")

        myuser = User.objects.create_user(username , email , pass1)
        myuser.first_name = fname
        myuser.last_name = lname

        myuser.save()

        messages.success(request , "you're acount is created successfuly!")

        print(username , lname , fname , pass1 , pass2 , agree_terms)

        subject = "welcome to TechWithUs" 
        message = "Hi , Join us " 
        from_email = EMAIL_HOST_USER
        to_list = [myuser.email]
        send_mail(subject , message , from_email , to_list , fail_silently=True)

        return redirect('signin')
    
        # return render(request , "acount/signup.html")

        # Sending the email



class Signin(View):

    def get(self , request):
        
        return render(request , "acount/signin.html")

    def post(self ,request):

        username = request.POST["username"]
        pass1 = request.POST["pass1"]

        user = authenticate(username=username , password=pass1)

        if user is not  None:
            login(request , user)
            return redirect('flights')

        else:
            messages.error(request, "Erorr!")
            return redirect("signin")
         

class Signout(View):
    def get(self,request):
        logout(request)   
        messages.success(request , "you logged out successfuly!")
        return redirect('signin')




# Signup code 


# def signup(request):

#     if request.method == "GET":
#         return render(request , "acount/signup.html")

#     if request.method == "POST":

#         username = request.POST['username']
#         fname = request.POST['fname']
#         lname = request.POST['lname']
#         email = request.POST['email']
#         pass1 = request.POST['pass1']
#         pass2 = request.POST['pass2']
#         agree_terms = request.POST['agree_terms']

#         myuser = User.objects.create_user(username , email , pass1)
#         myuser.first_name = fname
#         myuser.last_name = lname

#         myuser.save()

#         messages.success(request , "you're acount is created successfuly!")

#         print(username , lname , fname , pass1 , pass2 , agree_terms)

#         return reverse_lazy('signin')
    
#     return render(request , "acount/signup.html")



# Signin code 




# def signin(request):

#     if request.method == "POST" :
#         username = request.POST["username"]
#         pass1 = request.POST["pass1"]

#         user = authenticate(username=username , password=pass1)

#         if user is not None:
#             login(request , user)
#             return render(request , "acount/signin.html")

#         else:
#             messages.error(request, "Erorr!")
#             return redirect("home")
   