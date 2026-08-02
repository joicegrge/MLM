from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template.loader import get_template
from django.template import loader 
from django.template import Context
from mlm import models
from django.views.decorators.csrf import csrf_exempt

from django.contrib import messages

from django.core.files.storage import FileSystemStorage
from mlm.settings import EMAIL_HOST_USER
from django.core.mail import send_mail
from django.views.decorators.cache import cache_control
from django.contrib.auth import authenticate, login, logout
from datetime import datetime, timedelta


def index(request):
        
        return render(request,'visitor/index.html')

def about(request):
        
        return render(request,'visitor/about.html')
        
 
def login(request):
     
    context={ };# {key: value}
    return render(request,'visitor/login.html',context)

def register(request):
     
    context={ };# {key: value}   
    return render(request,'visitor/register.html',context)
def register_by_pid(request,pid):
     
    context={ 'pid':pid };# {key: value}   
    return render(request,'visitor/register.html',context)
@csrf_exempt    
def save_register(request):
    name=request.POST["name"]
    referral_id=request.POST["referral_id"]
    spill_over_id=request.POST["spill_over_id"]
    
    phone=request.POST["phone"] 
    email=request.POST["email"]
    password=request.POST["password"]
    password_confirmation=request.POST["password_confirmation"]
    if password==password_confirmation : 
        lc = models.Login.objects.filter(user_name=email) # select * from login where username='xxxx'
        usertype="customer";
        country_code="91";
        parent_id=0;
        l = len(lc)
        if l==0 :
            if spill_over_id=="":
                 spill_over_id=0;
            old_regs=models.Registration.objects.filter(id=spill_over_id)
            if len(old_regs)>0 :
                 reg= old_regs[0]
                 parent_id = reg.id;
            else:
                  
                 old_regs=models.Registration.objects.all()
                 if len(old_regs)>0 :
                    reg= old_regs[0]
                    parent_id = reg.id;

            obj1 =models.Login(user_name=email,user_type=usertype,password=password)# insert into login(...) values(..)
            obj1.save()
            user_status ='inactive'
            obj2 = models.Registration(name=name,fk_referal_id=referral_id,fk_parent_id=parent_id,phone=phone, email=email,country_code=country_code,user_status=user_status )
            obj2.save()


            fk_user_id = obj2.id
            percentage ='20'
            obj3 = models.Profilecompletion(fk_user_id=fk_user_id,percentage=percentage )
            obj3.save()
            
            return redirect("login1")
        else:
            messages.error(request, 'Email already exist')
            return redirect("register")
    else:
            messages.error(request, 'Password mismatch')
            return redirect("register")

@csrf_exempt
def checklogin(request):
    username1 = request.POST["username"]
    password1 = request.POST["password"]
    
    log_info = models.Login.objects.filter(user_name=username1,password=password1) # select * from login where username=value and password=value
    for info in log_info:
        if info.user_name == username1 and info.password==password1:
            if info.user_type == 'admin':
                request.session['semail'] = info.user_name
                request.session['usertype'] = info.user_type
                return redirect("../administartor/admindashboard")
            elif info.user_type == 'customer':
                request.session['semail'] = info.user_name
                request.session['usertype'] = info.user_type
                return redirect("../customer/customerdashboard")
           
        else:
            messages.error(request, 'invalid data entered')
            return redirect("login1")
    messages.error(request, 'invalid data entered')
    return redirect("login1")

def logout1(request):

    return  redirect('index')


@csrf_exempt    
def save_enquery(request):
    name=request.POST["name"]
    email=request.POST["email"]
    subject=request.POST["subject"]
       
    message=request.POST["message"] 
     
    obj3 = models.Enquiries(name=name,email=email,subject=subject,message=message )
    obj3.save()
    messages.error(request, 'Enquery Sent')
    return redirect("index")