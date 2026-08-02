from django.urls import path

from . import views

urlpatterns = [
    
    path('customerdashboard', views.customerdashboard, name='customerdashboard'),
    path('profile', views.profile, name='profile'),
   path('upload_photo', views.upload_photo, name='upload_photo'),
    path('account', views.account, name='account'),
   path('update_account', views.update_account, name='update_account'),
   path('save_kyc', views.save_kyc, name='save_kyc'),
   path('delete_kyc/<int:kid>', views.delete_kyc, name='delete_kyc'),
    path('new_payment', views.new_payment, name='new_payment'),
   path('save_payments', views.save_payments, name='save_payments'),
 path('payment_history', views.payment_history, name='payment_history'),
 path('cust_network', views.cust_network, name='cust_network'),
 path('receiptview', views.receiptview, name='receiptview'),
 path('my_commision', views.my_commision, name='my_commision'),
path('my_commision_request', views.my_commision_request, name='my_commision_request'),
path('save_commision_request', views.save_commision_request, name='save_commision_request'),
  path('delete_commision_request/<int:rid>', views.delete_commision_request, name='delete_commision_request'),
  path('c_change_password', views.c_change_password, name='c_change_password'),
  path('update_change_password', views.update_change_password, name='update_change_password'),

]