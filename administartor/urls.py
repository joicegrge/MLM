from django.urls import path

from . import views

urlpatterns = [
    
    path('admindashboard', views.admindashboard, name='admindashboard'),
    path('new_users', views.new_users, name='new_users'),
    path('approved_users', views.approved_users, name='approved_users'),
    path('user_network', views.user_network, name='user_network'),
    path('sub_payments', views.sub_payments, name='sub_payments'),
    path('show_all_customer', views.show_all_customer, name='show_all_customer'),
    path('sub_payments_report', views.sub_payments_report, name='sub_payments_report'),
     path('gen_commision', views.gen_commision, name='gen_commision'),
     path('activate_user/<int:rid>', views.activate_user, name='activate_user'),
      path('get_childview', views.get_childview, name='get_childview'),
   
     path('show_single_user/<int:rid>', views.show_single_user, name='show_single_user'),
      path('activate_kyc/<int:kid>', views.activate_kyc, name='activate_kyc'),
       path('show_enquiry', views.show_enquiry, name='show_enquiry'),
    path('new_commision_request', views.new_commision_request, name='new_commision_request'),
    path('pay_commision_request/<int:rid>', views.pay_commision_request, name='pay_commision_request'),
  path('paid_commision_request', views.paid_commision_request, name='paid_commision_request'),

   
]