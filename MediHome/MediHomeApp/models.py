from django.db import models
from django.utils import timezone


# Create your models here.
class Login(models.Model):
    email=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    status=models.IntegerField()
    def __str__(self):
        return self.email

class Doctor(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    photo=models.FileField()
    district=models.CharField(max_length=50)
    dob=models.DateField()
    phno=models.IntegerField()
    gender=models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    experience=models.IntegerField()
    licensephoto=models.FileField()
    department=models.CharField(max_length=50)
    medregno=models.IntegerField()
    consultfee=models.IntegerField()
    action=models.CharField(max_length=50)
    def __str__(self):
        return self.name


class Patient(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    photo=models.FileField()
    dob=models.DateField()
    age=models.IntegerField()
    phno=models.IntegerField()
    gender=models.CharField(max_length=50)
    location=models.URLField(max_length=900)
    district=models.CharField(max_length=50)
    bloodgroup=models.CharField(max_length=50)
    address=models.TextField()
    def __str__(self):
        return self.name


class Pharmacy(models.Model):
    pharmname=models.CharField(max_length=50)
    photo = models.FileField()
    ownername=models.CharField(max_length=50)
    phno=models.IntegerField()
    email=models.EmailField()
    district=models.CharField(max_length=50)
    licensephoto=models.FileField()
    address=models.TextField()
    action=models.CharField(max_length=50)
    def __str__(self):
        return self.pharmname


class PatientPrescription(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    pharmacy=models.ForeignKey(Pharmacy, on_delete=models.CASCADE)
    prescriptionphoto=models.FileField()
    note = models.TextField(blank=True, null=True)
    deliveryboy = models.TextField(blank=True, null=True)
    status=models.CharField(max_length=50, default='pending')
    date = models.DateField()


class Billing(models.Model):
    patientprescription = models.ForeignKey(
        PatientPrescription,
        on_delete=models.CASCADE,
        related_name='bills'  # <--- Add this
    )
    medicinename = models.CharField(max_length=50)
    qty = models.IntegerField()
    unitprice = models.IntegerField()
    total = models.IntegerField()
    totaldue = models.IntegerField()
    date = models.DateField()
    payment = models.CharField(max_length=50, default='pending')

class Deliveryboy(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    photo=models.FileField()
    dob=models.DateField()
    phno=models.IntegerField()
    gender=models.CharField(max_length=50)
    district=models.CharField(max_length=50)
    address=models.TextField()
    licensephoto=models.FileField()
    idproof=models.FileField()
    action=models.CharField(max_length=50)
    work_status = models.CharField(max_length=30, default='Free')
    def __str__(self):
        return self.name

class District(models.Model):
    district=models.CharField(max_length=50)
    def __str__(self):
        return self.district

class Department(models.Model):
    department=models.CharField(max_length=50)
    def __str__(self):
        return self.department

class Booking(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time  = models.CharField(max_length=50)
    message = models.TextField()
    status = models.CharField(max_length=50, default='pending')

    def __str__(self):
        return f"{self.patient.name} → {self.doctor.name}"

class Payment(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    def __str__(self):
        return f"Payment for {self.booking.patient.name} ({self.date})"



class Medicine(models.Model):
    medname = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200)
    dosage=models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    medicine_image = models.FileField()
    expiry_date = models.DateField()
    pharmacy = models.ForeignKey(Pharmacy, on_delete=models.CASCADE)
    def __str__(self):
        return self.medname




class PasswordReset(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE, null=True, blank=True)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE, null=True, blank=True)
    deliveryboy=models.ForeignKey(Deliveryboy,on_delete=models.CASCADE, null=True, blank=True)
    pharmacy=models.ForeignKey(Pharmacy,on_delete=models.CASCADE, null=True, blank=True)
    token=models.CharField(max_length=4)


class Prescription(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateField()
    weight = models.IntegerField()
    medicinename = models.CharField(max_length=50)
    schedule =  models.CharField(max_length=50)
    days = models.CharField(max_length=50)
    refills = models.CharField(max_length=50)

    def __str__(self):
        # Accessing the patient name through the Booking relationship
        patient_name = self.booking.patient.name if self.booking and self.booking.patient else "No Patient"
        return f"{patient_name} - {self.medicinename} ({self.date})"


class Feedback(models.Model):
   patient =models.ForeignKey(Patient, on_delete=models.CASCADE, null=True, blank=True)
   name = models.CharField(max_length=50)
   email = models.EmailField()
   phone = models.CharField(max_length=50)
   message = models.TextField()

   def __str__(self):
       # Shows the name and the first 30 characters of the message
       return f"Feedback from {self.name}: {self.message[:30]}..."







