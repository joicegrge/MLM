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

from datetime import date

def admindashboard(request):
        
        return render(request,'admin/dashboard.html')


def new_users(request):
        users = models.Registration.objects.raw( "select * from registration where user_status='inactive'")
        context = {'users': users}
        return render(request,'admin/new_users.html',context)

def approved_users(request):
        users = models.Registration.objects.raw( "select * from registration where user_status='active' ")
        context = {'users': users}
        return render(request,'admin/approved_users.html',context)

def user_network(request):
        users = models.Registration.objects.raw( "select * from registration where fk_parent_id =''")
        context = {'users': users}
        return render(request,'admin/user_network.html',context)



def sub_payments(request):
         
        payments = models.Registration.objects.raw( "select *,s.status as pay_status from registration r join subscriptionpayments s on(r.id=s.fk_accept_id) where   s.status='paid'")
        context = {'payments': payments}
        return render(request,'admin/sub_payments.html',context)


def show_all_customer(request):
        users = models.Registration.objects.raw( "select * from registration  ")
        context = {'users': users}
        return render(request,'admin/show_all_customer.html',context)


def sub_payments_report(request):
         
        payments = models.Registration.objects.raw( "select *,s.status as pay_status from registration r join subscriptionpayments s on(r.id=s.fk_accept_id) where   s.status='paid'")
        context = {'payments': payments}
        return render(request,'admin/sub_payments_report.html',context)



def gen_commision(request):
         
        
        todays_date = date.today()
        year= todays_date.year
        month = todays_date.month
         
         
        status='not paid'
        subscriptions = models.Subscriptionpayments.objects.raw( "select  * from subscriptionpayments s join registration r on(r.id=fk_accept_id)  where month='"+str(month)+"' and year='"+str(year)+"' and s.status='paid'")
        for s in subscriptions:
                num_of_active_node=1;
                amount=0;
                commission_amount=8
                status='active'
                fk_accept_id =str(s.fk_accept_id)
                total=1;
                print("CHILD NODES "+str(fk_accept_id) )
                num_of_active_node=calculate_sub_child(subscriptions,total,fk_accept_id)
                
                print("TOTAL CHILD NODES "+str(fk_accept_id),num_of_active_node )
                amount=commission_amount * num_of_active_node;
                incomes = models.Incomedetails.objects.filter(fk_acct_id=s.fk_accept_id,month=month,year=year,status=status)
                if len(incomes)==0:

                        income = models.Incomedetails(fk_acct_id=s.fk_accept_id,num_of_active_node=num_of_active_node,amount=amount,commission_amount=commission_amount,month=month,year=year,status=status,date=todays_date)
                        income.save()
                else:
                      incomes.update(num_of_active_node=num_of_active_node,amount=amount)  
        
        incomedetails = models.Incomedetails.objects.raw( "select  * from incomedetails i   join registration r on(r.id=i.fk_acct_id)")
        context = {'incomedetails': incomedetails}

        return render(request,'admin/gen_commision.html',context)



def calculate_sub_child(subscriptions,total,reg_id):
         
        for sub in subscriptions:
                fk_parent_id =  (sub.fk_parent_id)
                 
                if sub.fk_parent_id == reg_id:
                        total=total+1;
                        
                        fk_accept_id =str(sub.fk_accept_id)
                        calculate_sub_child(subscriptions,total,fk_accept_id)
                          
                          
        return total
        

def activate_user(request,rid):
        users = models.Registration.objects.get(id=rid)
        users.user_status='active'
        users.save()
        
        return  redirect('approved_users')


def get_childview(request):
        parentid=request.GET["parentid"] 
        users = models.Registration.objects.raw( "select * from registration  where fk_parent_id="+str(parentid))
        context = {'users': users}
        return render(request,'admin/get_childview.html',context)


def show_single_user(request,rid):
         
        profile = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where r.id='"+str(rid)+"'")
        kycs = models.KycDocuments.objects.raw("select k.* from registration r join kyc_documents k on(r.id=k.fk_user_id) where r.id='"+str(rid)+"'")
        context = {'profile': profile[0],'kyc':kycs}
        return render(request,'admin/show_single_user.html',context)

def activate_kyc(request,kid):
    
   kyc= models.KycDocuments.objects.get(id=kid);
   kyc.status='active' 
   kyc.save()
    
   return redirect("approved_users")



def show_enquiry(request):
        enquiry = models.Enquiries.objects.all()
        context = {'enquiry': enquiry}
        return render(request,'admin/show_enquiry.html',context)




def new_commision_request(request):
         
        incomedetails = models.CommissionRequests.objects.raw( "select  * from commission_requests i   join registration r on(r.id=i.fk_user_id) where i.status='requested'")
        context = {'incomedetails': incomedetails}

        return render(request,'admin/show_commision_request.html',context)


def pay_commision_request(request,rid):
   
    cr= models.CommissionRequests.objects.get(request_id=rid)
     
    cr.status="paid" 
    cr.save()
    messages.success(request, 'Paid status successfully updated')
    return redirect("paid_commision_request")


def paid_commision_request(request):
         
        incomedetails = models.CommissionRequests.objects.raw( "select  * from commission_requests i   join registration r on(r.id=i.fk_user_id) where i.status='paid'")
        context = {'incomedetails': incomedetails}

        return render(request,'admin/show_paid_commision.html',context)
