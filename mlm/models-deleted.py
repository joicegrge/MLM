# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Cards(models.Model):
    id = models.BigAutoField(primary_key=True)
    card_no = models.CharField(max_length=20, blank=True, null=True)
    cvv = models.CharField(max_length=20, blank=True, null=True)
    expiry_month = models.CharField(max_length=200, blank=True, null=True)
    expiry_year = models.CharField(max_length=191, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cards'


class CommissionPayments(models.Model):
    id = models.BigAutoField(primary_key=True)
    voucher_id = models.BigIntegerField()
    pout_id = models.CharField(max_length=20, blank=True, null=True)
    fk_request_id = models.PositiveBigIntegerField(blank=True, null=True)
    amount = models.CharField(max_length=200, blank=True, null=True)
    tds_percentage = models.CharField(max_length=200, blank=True, null=True)
    tds_amount = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'commission_payments'


class CommissionSettings(models.Model):
    id = models.BigAutoField(primary_key=True)
    amount = models.CharField(max_length=200, blank=True, null=True)
    status = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    total = models.CharField(max_length=200, blank=True, null=True)
    reference_no = models.CharField(max_length=200, blank=True, null=True)
    date = models.CharField(max_length=20, blank=True, null=True)
    fk_wallet_id = models.PositiveBigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'commission_settings'


class Enquiries(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=200, blank=True, null=True)
    email = models.CharField(max_length=20, blank=True, null=True)
    subject = models.CharField(max_length=20, blank=True, null=True)
    message = models.CharField(max_length=20, blank=True, null=True)
    reply = models.CharField(max_length=20, blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'enquiries'


class Incomedetails(models.Model):
    income_id = models.BigAutoField(primary_key=True)
    fk_acct_id = models.PositiveBigIntegerField(blank=True, null=True)
    fk_wallet_id = models.PositiveBigIntegerField(blank=True, null=True)
    num_of_active_node = models.CharField(max_length=200, blank=True, null=True)
    amount = models.CharField(max_length=200, blank=True, null=True)
    commission_amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.CharField(max_length=200)
    year = models.CharField(max_length=200)
    date = models.CharField(max_length=200, blank=True, null=True)
    remarks = models.CharField(max_length=20, blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'incomedetails'


class KycDocuments(models.Model):
    id = models.BigAutoField(primary_key=True)
    fk_user_id = models.PositiveBigIntegerField(blank=True, null=True)
    type = models.CharField(max_length=20, blank=True, null=True)
    identification_number = models.CharField(db_column='Identification_number', max_length=200, blank=True, null=True)  # Field name made lowercase.
    path = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    remarks = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'kyc_documents'


class Login(models.Model):
    user_name = models.CharField(primary_key=True, max_length=200)
    password = models.CharField(max_length=200)
    user_type = models.CharField(max_length=200)

    class Meta:
        managed = False
        db_table = 'login'


class Profilecompletion(models.Model):
    id = models.BigAutoField(primary_key=True)
    fk_user_id = models.PositiveBigIntegerField(blank=True, null=True)
    percentage = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'profilecompletion'


class Registration(models.Model):
    id = models.BigAutoField(primary_key=True)
    email = models.CharField(unique=True, max_length=20)
    country_code = models.CharField(max_length=200)
    phone = models.CharField(unique=True, max_length=200)
    address = models.TextField(blank=True, null=True)
    user_image = models.CharField(max_length=250, blank=True, null=True)
    gstin = models.CharField(max_length=200, blank=True, null=True)
    email_verified_at = models.DateTimeField(blank=True, null=True)
    password = models.CharField(max_length=200)
    confirm_password = models.CharField(max_length=200)
    secondary_password = models.CharField(max_length=200, blank=True, null=True)
    account_holder_name = models.CharField(max_length=200, blank=True, null=True)
    bank_name = models.CharField(max_length=200, blank=True, null=True)
    branch_name = models.CharField(max_length=200, blank=True, null=True)
    acct_no = models.CharField(max_length=200, blank=True, null=True)
    ifsc_code = models.CharField(max_length=200, blank=True, null=True)
    income = models.CharField(max_length=200, blank=True, null=True)
    phone_otp = models.CharField(max_length=200, blank=True, null=True)
    email_otp = models.CharField(max_length=200, blank=True, null=True)
    phone_status = models.CharField(max_length=200, blank=True, null=True)
    email_status = models.CharField(max_length=20, blank=True, null=True)
    user_status = models.CharField(max_length=20, blank=True, null=True)
    user_type = models.CharField(max_length=20, blank=True, null=True)
    type = models.CharField(max_length=20, blank=True, null=True)
    name = models.CharField(max_length=200)
    fk_referal_id = models.CharField(max_length=200)
    fk_parent_id = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    remarks = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'registration'


class Settings(models.Model):
    settings_id = models.BigAutoField(primary_key=True)
    subscription_fee = models.CharField(max_length=200, blank=True, null=True)
    cgst_rate = models.CharField(max_length=200, blank=True, null=True)
    cgst_amount = models.CharField(max_length=200, blank=True, null=True)
    sgst_rate = models.CharField(max_length=200, blank=True, null=True)
    sgst_amount = models.CharField(max_length=200, blank=True, null=True)
    gst = models.CharField(max_length=200, blank=True, null=True)
    cess = models.CharField(max_length=200, blank=True, null=True)
    percentage = models.CharField(max_length=200, blank=True, null=True)
    status = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    cess_field = models.DateTimeField(db_column='cess_', blank=True, null=True)  # Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'settings'


class Subscriptionpayments(models.Model):
    id = models.BigAutoField(primary_key=True)
    fk_accept_id = models.PositiveBigIntegerField(blank=True, null=True)
    subscription_fee = models.CharField(max_length=200, blank=True, null=True)
    gst = models.CharField(max_length=200, blank=True, null=True)
    amount = models.CharField(max_length=200, blank=True, null=True)
    paid_date = models.CharField(max_length=200, blank=True, null=True)
    fk_transaction_id = models.PositiveBigIntegerField(blank=True, null=True)
    month = models.CharField(max_length=200, blank=True, null=True)
    year = models.CharField(max_length=200, blank=True, null=True)
    status = models.CharField(max_length=200, blank=True, null=True)
    commission_amount = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subscriptionpayments'


class Tds(models.Model):
    tds_percentage = models.CharField(db_column='Tds_percentage', max_length=11)  # Field name made lowercase.
    status = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'tds'


class Transaction(models.Model):
    transaction_id = models.BigAutoField(primary_key=True)
    invoice_number = models.CharField(unique=True, max_length=200, blank=True, null=True)
    fk_user_id = models.PositiveBigIntegerField(blank=True, null=True)
    fk_wallet_id = models.PositiveBigIntegerField(blank=True, null=True)
    subscription_fee = models.CharField(max_length=200, blank=True, null=True)
    sgst = models.CharField(max_length=200, blank=True, null=True)
    cgst = models.CharField(max_length=200, blank=True, null=True)
    cess = models.CharField(max_length=200, blank=True, null=True)
    gst = models.CharField(max_length=200, blank=True, null=True)
    amount = models.CharField(max_length=200, blank=True, null=True)
    date = models.CharField(max_length=200, blank=True, null=True)
    paid_from = models.CharField(max_length=200, blank=True, null=True)
    reference_no = models.CharField(max_length=200, blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'transaction'
