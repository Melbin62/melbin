from django.contrib import admin
from razorpay import Order

from .models import *
# Register your models here.

admin.site.register(Login)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Pharmacy)
admin.site.register(Deliveryboy)
admin.site.register(District)
admin.site.register(Department)
admin.site.register(Booking)
admin.site.register(Medicine)
admin.site.register(Payment)
admin.site.register(PasswordReset)
admin.site.register(Prescription)
admin.site.register(Feedback)
admin.site.register(PatientPrescription)
admin.site.register(Billing)