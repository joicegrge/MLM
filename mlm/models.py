# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Cards(models.Model):
    id = models.BigAutoField(primary_key=True)
    card_no = models.CharField(max_length=20, blank=True, null=True)
    cvv = models.CharField(max_length=20, blank=True, null=True)
    expiry_month = models.CharField(max_length=10, blank=True, null=True)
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
    amount = models.CharField(max_length=10, blank=True, null=True)
    tds_percentage = models.CharField(max_length=10, blank=True, null=True)
    tds_amount = models.CharField(max_length=10, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'commission_payments'


class CommissionRequests(models.Model):
    request_id = models.BigAutoField(primary_key=True)
    fk_user_id = models.PositiveBigIntegerField(blank=True, null=True)
    amount = models.CharField(max_length=191, blank=True, null=True)
    date = models.CharField(max_length=191, blank=True, null=True)
    remarks = models.CharField(max_length=191, blank=True, null=True)
    status = models.CharField(max_length=191, blank=True, null=True)
    tds_status = models.CharField(max_length=200)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'commission_requests'


class CommissionSettings(models.Model):
    id = models.BigAutoField(primary_key=True)
    amount = models.CharField(max_length=10, blank=True, null=True)
    status = models.CharField(max_length=10, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    total = models.CharField(max_length=10, blank=True, null=True)
    reference_no = models.CharField(max_length=10, blank=True, null=True)
    date = models.CharField(max_length=20, blank=True, null=True)
    fk_wallet_id = models.PositiveBigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'commission_settings'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Enquiries(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=10, blank=True, null=True)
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
    num_of_active_node = models.CharField(max_length=10, blank=True, null=True)
    amount = models.CharField(max_length=10, blank=True, null=True)
    commission_amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.CharField(max_length=10)
    year = models.CharField(max_length=10)
    date = models.CharField(max_length=10, blank=True, null=True)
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
    identification_number = models.CharField(db_column='Identification_number', max_length=10, blank=True, null=True)  # Field name made lowercase.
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
    percentage = models.CharField(max_length=10, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'profilecompletion'


class Registration(models.Model):
    id = models.BigAutoField(primary_key=True)
    email = models.CharField(max_length=200)
    country_code = models.CharField(max_length=200)
    phone = models.CharField(max_length=200)
    address = models.TextField(blank=True, null=True)
    user_image = models.CharField(max_length=50, blank=True, null=True)
    gstin = models.CharField(max_length=200, blank=True, null=True)
    email_verified_at = models.DateTimeField(blank=True, null=True)
    password = models.CharField(max_length=200)
    confirm_password = models.CharField(max_length=10)
    secondary_password = models.CharField(max_length=10, blank=True, null=True)
    account_holder_name = models.CharField(max_length=200, blank=True, null=True)
    bank_name = models.CharField(max_length=200, blank=True, null=True)
    branch_name = models.CharField(max_length=200, blank=True, null=True)
    acct_no = models.CharField(max_length=200, blank=True, null=True)
    ifsc_code = models.CharField(max_length=200, blank=True, null=True)
    income = models.CharField(max_length=10, blank=True, null=True)
    phone_otp = models.CharField(max_length=10, blank=True, null=True)
    email_otp = models.CharField(max_length=10, blank=True, null=True)
    phone_status = models.CharField(max_length=10, blank=True, null=True)
    email_status = models.CharField(max_length=20, blank=True, null=True)
    user_status = models.CharField(max_length=20, blank=True, null=True)
    user_type = models.CharField(max_length=20, blank=True, null=True)
    type = models.CharField(max_length=20, blank=True, null=True)
    name = models.CharField(max_length=200)
    fk_referal_id = models.CharField(max_length=10)
    fk_parent_id = models.CharField(max_length=10)
    status = models.CharField(max_length=10)
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'registration'


class Settings(models.Model):
    settings_id = models.BigAutoField(primary_key=True)
    subscription_fee = models.CharField(max_length=10, blank=True, null=True)
    cgst_rate = models.CharField(max_length=10, blank=True, null=True)
    cgst_amount = models.CharField(max_length=10, blank=True, null=True)
    sgst_rate = models.CharField(max_length=10, blank=True, null=True)
    sgst_amount = models.CharField(max_length=10, blank=True, null=True)
    gst = models.CharField(max_length=10, blank=True, null=True)
    cess = models.CharField(max_length=10, blank=True, null=True)
    percentage = models.CharField(max_length=10, blank=True, null=True)
    status = models.CharField(max_length=10, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    cess_field = models.DateTimeField(db_column='cess_', blank=True, null=True)  # Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'settings'


class Subscriptionpayments(models.Model):
    id = models.BigAutoField(primary_key=True)
    fk_accept_id = models.PositiveBigIntegerField(blank=True, null=True)
    subscription_fee = models.CharField(max_length=10, blank=True, null=True)
    gst = models.CharField(max_length=10, blank=True, null=True)
    amount = models.CharField(max_length=10, blank=True, null=True)
    paid_date = models.CharField(max_length=10, blank=True, null=True)
    fk_transaction_id = models.PositiveBigIntegerField(blank=True, null=True)
    month = models.CharField(max_length=10, blank=True, null=True)
    year = models.CharField(max_length=10, blank=True, null=True)
    status = models.CharField(max_length=10, blank=True, null=True)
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
    invoice_number = models.CharField(unique=True, max_length=10, blank=True, null=True)
    fk_user_id = models.PositiveBigIntegerField(blank=True, null=True)
    fk_wallet_id = models.PositiveBigIntegerField(blank=True, null=True)
    subscription_fee = models.CharField(max_length=10, blank=True, null=True)
    sgst = models.CharField(max_length=10, blank=True, null=True)
    cgst = models.CharField(max_length=10, blank=True, null=True)
    cess = models.CharField(max_length=10, blank=True, null=True)
    gst = models.CharField(max_length=10, blank=True, null=True)
    amount = models.CharField(max_length=10, blank=True, null=True)
    date = models.CharField(max_length=10, blank=True, null=True)
    paid_from = models.CharField(max_length=10, blank=True, null=True)
    reference_no = models.CharField(max_length=10, blank=True, null=True)
    status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'transaction'
