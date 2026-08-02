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
from django.core.files.storage import FileSystemStorage 
from mlm.settings import MEDIA_ROOT
from datetime import date
def customerdashboard(request):
        
        email = request.session['semail']
        profiles = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where email='"+email+"'")
        profile = profiles[0]
        todays_date = date.today()
        year= todays_date.year
        month = todays_date.month
        fk_user_id= str(profile.id)
         
        status='not paid'
        subscriptions = models.Subscriptionpayments.objects.filter(fk_accept_id=fk_user_id,month=month,year=year,status=status)
        sub_len = len(subscriptions)
        if sub_len == 0 :
            sub= models.Subscriptionpayments(fk_accept_id=fk_user_id,	subscription_fee=100,month=month,year=year,status=status)
            sub.save()
        #update profile completion
        kyc_doc = models.KycDocuments.objects.filter(fk_user_id=profile.id)
        percentage=20;
        kyc_len= len(kyc_doc);
        kyc_per= kyc_len*10;
        
        user_image=  profile.user_image
        if user_image:
            kyc_per = kyc_per + 50
        total_kyc = percentage +kyc_per      
        profiel_cmp = models.Profilecompletion.objects.filter(fk_user_id=profile.id)
        profiel_cmp.update(percentage=total_kyc)      
       
        profiles = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where email='"+email+"'")
        

        


        context = {'profile': profile,'percentage':total_kyc}
        return render(request,'customer/dashboard.html',context)

def profile(request):
        
        email = request.session['semail']
        profiles = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where email='"+email+"'")
        kycs = models.KycDocuments.objects.raw("select k.* from registration r join kyc_documents k on(r.id=k.fk_user_id) where email='"+email+"'")
        profile = profiles[0]
        Referrals  = models.Registration.objects.raw( "select * from registration  where fk_referal_id='"+str(profile.id)+"'")
        
        total_Referrals =len(Referrals)
        users = models.Registration.objects.raw( "select * from registration ")
        total=0;
        fk_accept_id =str(profile.id)
        num_of_active_node=calculate_sub_child(users,total,fk_accept_id)

        context = {'profile': profile,'kyc':kycs,'num_of_active_node':num_of_active_node,'total_referrals':total_Referrals}
        return render(request,'customer/profile.html',context)


def calculate_sub_child(subscriptions,total,reg_id):
         
        for sub in subscriptions:
                fk_parent_id =  (sub.fk_parent_id)
                 
                if sub.fk_parent_id == reg_id:
                        total=total+1;
                        
                        fk_accept_id =str(sub.id)
                        return calculate_sub_child(subscriptions,total,fk_accept_id)
                          
                          
        return total

@csrf_exempt
def upload_photo(request):
 
     
    adddocument = request.FILES['user_image']
    if valid_url_extension(adddocument.name)==False :
        messages.error(request, 'Please upload JPEG,JPG or PNG Format')
        return redirect("customerdashboard") 
    fs = FileSystemStorage()
    simg = fs.save(adddocument.name, adddocument)
    email = request.session['semail']
    profiles = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where email='"+email+"'")
    profile=profiles[0]

    pro_obj= models.Registration.objects.get(id=profile.id)
    pro_obj.user_image=simg
    pro_obj.save() 




    return redirect("profile")

def valid_url_extension(url):
    VALID_IMAGE_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png",
   
]
    return any([url.endswith(e) for e in VALID_IMAGE_EXTENSIONS])  
 


def account(request):
        
        email = request.session['semail']
        profile = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where email='"+email+"'")

        context = {'profile': profile[0]}
        return render(request,'customer/account.html',context)


@csrf_exempt
def update_account(request):
 
    account_holder_name=request.POST["account_holder_name"]
    bank_name=request.POST["bank_name"]
    branch_name=request.POST["branch_name"]
    
    acct_no=request.POST["acct_no"] 
    ifsc_code=request.POST["ifsc_code"] 
        
        
		
		
		 
    email = request.session['semail']
    profiles = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where email='"+email+"'")
    profile=profiles[0]

    pro_obj= models.Registration.objects.get(id=profile.id)
    pro_obj.account_holder_name=account_holder_name
    pro_obj.bank_name=bank_name
    pro_obj.branch_name=branch_name
    pro_obj.acct_no=acct_no
    pro_obj.ifsc_code=ifsc_code 


    pro_obj.save() 
    return redirect("account")


@csrf_exempt
def save_kyc(request):
  
    type=request.POST["type"]
    identification_number=request.POST["identification_number"] 
    fk_user_id=request.POST["fk_user_id"] 
    
    adddocument = request.FILES['doc_file']
    if valid_url_extension(adddocument.name)==False :
        messages.error(request, 'Please upload JPEG,JPG or PNG Format')
        return redirect("customerdashboard") 
    fs = FileSystemStorage()
    simg = fs.save(adddocument.name, adddocument)
    status ='inactive' 
    pro_obj= models.KycDocuments(fk_user_id=fk_user_id,type=type,identification_number=identification_number,path=simg,status=status)
    pro_obj.user_image=simg
    pro_obj.save() 
    return redirect("profile")


def delete_kyc(request,kid):
    
   kyc= models.KycDocuments.objects.get(id=kid);
    
   kyc.delete()
    
   return redirect("profile")




def new_payment(request):
        
        email = request.session['semail']
        profiles = models.Registration.objects.raw( "select * from registration r join profilecompletion pc on(r.id=pc.fk_user_id) where email='"+email+"'")
        profile = profiles[0]
        todays_date = date.today()
        year= todays_date.year
        month = todays_date.month
        fk_user_id= str(profile.id)
         
        status='not paid'
        subscriptions = models.Subscriptionpayments.objects.filter(fk_accept_id=fk_user_id,month=month,year=year,status=status)
             

        context = {'profile': profile,'subscriptions':subscriptions}
        return render(request,'customer/new_payment.html',context)


@csrf_exempt    
def save_payments(request):
    card_number = request.POST["card_number"]
    exp_month = request.POST["exp_month"]
    exp_year = request.POST["exp_year"]
    cvv_number = request.POST["cvv_number"]
   
    fee_amount = request.POST["fee_amount"]
    sub_id = request.POST["sub_id"] 
      
        
    accountno = models.Cards.objects.filter(card_no=card_number,expiry_month=exp_month,expiry_year=exp_year,cvv=cvv_number)
        
        
    l1=len(accountno)
    if l1==1:
        
        fees = models.Subscriptionpayments.objects.get(id=sub_id)
        fk_user_id = fees.fk_accept_id
        subscription_fee = fees.subscription_fee
        sgst=6
        cgst=6
        cess=0
        gst=12
        amount=int(subscription_fee)+gst
        pay_date  = date.today()
        paid_from="card"
        reference_no=""
        status="paid"	
        trans= models.Transaction(fk_user_id=fk_user_id,subscription_fee=subscription_fee,sgst=sgst,	cgst=cgst,	cess=cess,	gst=gst,	amount=amount,	date=pay_date,	paid_from=paid_from,	reference_no=reference_no,	status=status	)
        trans.save()


        fees.status='paid'
        fees.paid_date=pay_date
        fees.fk_transaction_id=trans.transaction_id
        
        fees.save()
        messages.success(request, 'Payment Successfully Completed')
        return redirect('payment_history')
        
    else:
             
        messages.error(request, 'card not found!')
        link ="new_payment"
        return redirect(link)
    

def payment_history(request):
        
        email = request.session['semail']
        payments = models.Registration.objects.raw( "select s.* from registration r join subscriptionpayments s on(r.id=s.fk_accept_id) where email='"+email+"' and s.status='paid'")
        context = {'payments': payments}
        return render(request,'customer/payment_history.html',context)

def cust_network(request):
        email = request.session['semail']
        users = models.Registration.objects.raw( "select * from registration where email='"+email+"'  ")
        register= users[0]
        network = models.Registration.objects.filter(fk_parent_id=register.id)
        context = {'network': network}
        return render(request,'customer/cust_network.html',context)


def receiptview(request):
        email = request.session['semail']
        payments = models.Registration.objects.raw( "select s.* from registration r join subscriptionpayments s on(r.id=s.fk_accept_id) where email='"+email+"' and s.status='paid'")
        context = {'payments': payments}
        return render(request,'customer/receiptview.html',context)


def my_commision(request):
        email = request.session['semail'] 
        incomedetails = models.Incomedetails.objects.raw( "select  * from incomedetails i   join registration r on(r.id=i.fk_acct_id) where r.email='"+email+"'")
        context = {'incomedetails': incomedetails}

        return render(request,'customer/my_commision.html',context)




def my_commision_request(request):
        email = request.session['semail'] 
        incomedetails = models.CommissionRequests.objects.raw( "select  * from commission_requests i   join registration r on(r.id=i.fk_user_id) where r.email='"+email+"'")
        context = {'incomedetails': incomedetails}

        return render(request,'customer/my_commision_request.html',context)

@csrf_exempt
def save_commision_request(request):
  
    amount=request.POST["amount"]
    remarks=request.POST["remarks"]
    
    email = request.session['semail']
    users = models.Registration.objects.raw( "select * from registration where email='"+email+"'  ")
    register= users[0] 
    fk_user_id  = register.id;
    curdate=date.today() 
    status ='requested' 
    
    tds_status=""
    cr= models.CommissionRequests(fk_user_id=fk_user_id,amount=amount,date=curdate,remarks=remarks,status=status,tds_status=tds_status)
     
    cr.save() 
    messages.success(request, 'Amount Successfully Requested')
    return redirect("my_commision_request")



def delete_commision_request(request,rid):
   
    cr= models.CommissionRequests.objects.get(request_id=rid)
     
    cr.delete() 
    messages.success(request, 'Amount Successfully Deleted')
    return redirect("my_commision_request")



def c_change_password(request):
        context = {}

        return render(request,'customer/changepassword.html',context)

@csrf_exempt
def update_change_password(request):
    email=request.session['semail']
    npassword = request.POST["npassword"]
    cpassword = request.POST["cpassword"]
    if npassword == cpassword:
        log = models.Login.objects.filter(user_name=email)
        log.update(password=npassword)
        messages.success(request, 'password changed  successfully')
        return redirect("logout")

    else:
        messages.success(request, 'password mismatch')
        return redirect("c_change_password")  
