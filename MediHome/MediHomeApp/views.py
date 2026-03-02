from django.contrib.admin import action
from django.shortcuts import render,redirect
from.models import *
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Q,F
from django.conf import settings
import razorpay
from django.utils.crypto import get_random_string
from  django.core.mail import send_mail
from datetime import datetime
from datetime import date
from django.db.models import Count, Sum
from django.utils import timezone
from datetime import timedelta
from django.core.files.storage import default_storage
import datetime
# Create your views here.

razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def home(request):
    return render(request, 'home.html')

def homedoctor(request):
    d=Doctor.objects.filter(action='confirm')
    return render(request, 'homedoctor.html',{'d':d})
def homecontact(request):
    return render(request, 'homecontact.html')

def doctreg(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        photo = request.FILES['photo']
        district = request.POST['district']
        dob = request.POST['dob']
        phno = request.POST['phno']
        gender = request.POST['gender']
        licensephoto = request.FILES['licensephoto']
        experience = request.POST['experience']
        department = request.POST['department']
        address = request.POST['address']
        medregno = request.POST['medregno']
        consultfee=request.POST['consultfee']
        password = request.POST['password']
        x = Doctor.objects.filter(medregno=medregno)
        y = Doctor.objects.filter(email=email)
        if list(x) == []:
            if list(y) == []:
                data = Doctor.objects.create(name=name, email=email, photo=photo, district=district, dob=dob, phno=phno, gender=gender,experience=experience, licensephoto=licensephoto, department=department, address=address, medregno=medregno, consultfee=consultfee, action='pending')
                data.save()
                data1 = Login.objects.create(email=email, password=password, status=4)
                data1.save()
                return render(request, 'login.html')
            else:
                url = 'doctreg'
                msg = '''<script>alert('Email already exist')
                       window.location='%s'</script>''' % (url)
                return HttpResponse(msg)

        else:
            url = 'doctreg'
            msg = '''<script>alert('Docter already exist')
                   window.location='%s'</script>''' % (url)
            return HttpResponse(msg)

    else:
        data1 = Department.objects.all()
        data2 = District.objects.all()
        return render(request, 'doctreg.html',{'dept':data1,'dist':data2})


def patientreg(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        photo = request.FILES['photo']
        dob = request.POST['dob']
        age = request.POST['age']
        phno = request.POST['phno']
        gender = request.POST['gender']
        location = request.POST['location']
        district = request.POST['district']
        bloodgroup = request.POST['bloodgroup']
        address = request.POST['address']
        password = request.POST['password']
        x = Patient.objects.filter(email=email)
        y = Patient.objects.filter(phno=phno)
        if list(x) == []:
            if list(y) == []:
                data = Patient.objects.create(name=name, email=email, photo=photo, dob=dob, age=age, phno=phno, gender=gender, location=location, district=district, bloodgroup=bloodgroup, address=address)
                data.save()
                data1 = Login.objects.create(email=email, password=password, status=1)
                data1.save()
                return render(request, 'login.html')
            else:
                url = 'patientreg'
                msg = '''<script>alert('Mobile number already exist')
                                                window.location='%s'</script>''' % (url)
                return HttpResponse(msg)

        else:
            url = 'patientreg'
            msg = '''<script>alert('Email already exist')
                                window.location='%s'</script>''' % (url)
            return HttpResponse(msg)

    else:
        data=District.objects.all()
        return render(request, 'patientreg.html',{'dist':data})



def deliveryreg(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        photo = request.FILES['photo']
        dob = request.POST['dob']
        phno = request.POST['phno']
        gender = request.POST['gender']
        district = request.POST['district']
        address = request.POST['address']
        licensephoto = request.FILES['licensephoto']
        idproof = request.FILES['idproof']
        password = request.POST['password']
        x = Deliveryboy.objects.filter(email=email)
        y = Deliveryboy.objects.filter(phno=phno)
        if list(x) == []:
            if list(y) == []:
                data = Deliveryboy.objects.create(name=name, email=email, photo=photo, dob=dob, phno=phno, gender=gender, district=district, address=address, licensephoto=licensephoto, idproof=idproof, action='pending')
                data.save()
                data1 = Login.objects.create(email=email, password=password, status=2)
                data1.save()
                return render(request, 'login.html')
            else:
                url = 'deliveryreg'
                msg = '''<script>alert('Mobile number already exist')
                                                        window.location='%s'</script>''' % (url)
                return HttpResponse(msg)

        else:
            url = 'deliveryreg'
            msg = '''<script>alert('Email already exist')
                                        window.location='%s'</script>''' % (url)
            return HttpResponse(msg)

    else:
        data=District.objects.all()
        return render(request, 'deliveryreg.html',{'dist':data})


def pharmacyreg(request):
    if request.method == 'POST':
        pharmname = request.POST['pharmname']
        ownername = request.POST['ownername']
        phno=request.POST['phno']
        email = request.POST['email']
        district = request.POST['district']
        licensephoto = request.FILES['licensephoto']
        photo = request.FILES['photo']
        address = request.POST['address']
        password = request.POST['password']
        x = Pharmacy.objects.filter(pharmname=pharmname)
        y = Pharmacy.objects.filter(email=email)
        if list(x) == []:
            if list(y) == []:
                data = Pharmacy.objects.create(pharmname=pharmname, ownername=ownername, phno=phno, email=email, district=district, licensephoto=licensephoto, photo=photo, address=address, action='pending')
                data.save()
                data1 = Login.objects.create(email=email, password=password, status=3)
                data1.save()
                return render(request, 'login.html')
            else:
                url = 'pharmacyreg'
                msg = '''<script>alert('Email already exist')
                                                               window.location='%s'</script>''' % (url)
                return HttpResponse(msg)

        else:
            url = 'pharmacyreg'
            msg = '''<script>alert('Pharmacy  already exist')
                                               window.location='%s'</script>''' % (url)
            return HttpResponse(msg)

    else:
        data=District.objects.all()
        return render(request, 'pharmacyreg.html',{'dist':data})




def login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        print(email,password)

        try:
            x = Login.objects.get(email=email)
            print(x)
            if x.password == password:
                if x.status==1 :
                    request.session['uid'] = email
                    print(x.status)
                    return redirect(profile)
                elif x.status==2:
                    y = Deliveryboy.objects.get(email=email)
                    if y.action == 'confirm':
                        request.session['delid']= email
                        return redirect(profile)
                    else:
                        messages.info(request, 'login failed,request is processing...')
                        return render(request,'login.html')
                elif x.status==3:
                    y = Pharmacy.objects.get(email=email)
                    if y.action == 'confirm':
                        request.session['phid']= email
                        return redirect(profile)
                    else:
                        messages.info(request, 'login failed,request is processing...')
                        return render(request,'login.html')
                elif x.status==4:
                    y = Doctor.objects.get(email=email)
                    if y.action == 'confirm':
                        request.session['doctid']= email
                        return redirect(profile)
                    else:
                        messages.info(request, 'login failed,request is processing...')
                        return render(request,'login.html')
                else:
                    request.session['aid'] = email
                    return redirect(profile)
            else:
                messages.info(request, 'login failed,password incorrect...')
                return render(request, 'login.html')
        except Exception:
            messages.info(request, 'login failed,incorrect email...')
            return render(request, 'login.html')
    else:
        return render(request,'login.html')


def profile(request):
    print("request.session")
    if 'uid' in request.session:
        data=Patient.objects.get(email=request.session['uid'])
        return render(request,'patienthome.html',{'r':data})
    elif 'delid' in request.session:
        deliveryboy = Deliveryboy.objects.get(email=request.session['delid'])
        data = PatientPrescription.objects.filter(deliveryboy=deliveryboy.name, status='Out for delivery').count()
        completed =  PatientPrescription.objects.filter(deliveryboy=deliveryboy.name, status='Delivered').count()

        return render(request, 'deliveryhome.html',{'r':deliveryboy,'data':data,'completed':completed})
    elif 'phid' in request.session:
        pharmacy =Pharmacy.objects.get(email=request.session['phid'])
        verified_deliveryboy_count = Deliveryboy.objects.filter(action='confirm').count()
        out_for_delivery_count = PatientPrescription.objects.filter(
            Q(status='Out for delivery') | Q(status='Order Placed'),
                pharmacy=pharmacy
        ).count()

        medicine_count = Medicine.objects.filter(pharmacy_id=pharmacy).count()
        return render(request, 'pharmhome.html', {'r': pharmacy,'deliveryboycount': verified_deliveryboy_count,'outfordeliverycount':out_for_delivery_count,'medicine_count':medicine_count})
    elif 'doctid' in request.session:
        doctor = Doctor.objects.get(email=request.session['doctid'])

        pending_confirm_count = Booking.objects.filter(
            doctor_id=doctor,
            status='Pending'
        ).values('patient').count()
        today = date.today()


        today_completed_count = Booking.objects.filter(
            doctor_id=doctor,
            status='Payment Completed',
            date=today
        ).count()


        appointments = Booking.objects.filter(
            doctor_id=doctor,
            date=today,
            status='Payment Completed'
        ).prefetch_related('prescription_set').order_by('time') # Optional: sorts by earliest time first


        return render(request, 'docterhome.html',{'r':doctor,'pending_confirm_count':pending_confirm_count,'today_completed_count':today_completed_count,'p':appointments})
    elif 'aid' in request.session:
        verified_doctors_count = Doctor.objects.filter(action='confirm').count()
        verified_pharmacy_count = Pharmacy.objects.filter(action='confirm').count()
        verified_deliveryboy_count = Deliveryboy.objects.filter(action='confirm').count()

        return render(request, 'adminhome.html',{'countdoct': verified_doctors_count, 'countpharm': verified_pharmacy_count,'countdeliveryboy': verified_deliveryboy_count})
    else:
        return render(request,'home.html')


def doctreq(request):
    if request.method=='GET':
         d=Doctor.objects.filter(action='pending')
         return render(request,'doctreq.html',{'r':d})
    else:
        return render(request,'adminhome.html')




def doctaccept(request):
    if request.method=='POST':
        a = request.POST['medregno']
        d = Doctor.objects.get(medregno=a)
        d.action='confirm'
        d.save()
        b=d.email
        send_mail('Account Created', 'Your request has been approved',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(doctreq)
    else:
        return render(request,'adminhome.html')


def doctreject(request):
    if request.method=='POST':
        a = request.POST['medregno']
        d = Doctor.objects.get(medregno=a)
        b=d.email
        d.delete()
        send_mail('Account Not Created', 'Your request has not been approved',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(doctreq)
    else:
        return render(request,'adminhome.html')

def viewdoctor(request):
    if request.method=='GET':
         d=Doctor.objects.filter(action='confirm')
         return render(request,'viewdoctor.html',{'r':d})
    else:
        return render(request,'adminhome.html')


def warningdoct(request):
    if request.method=='POST':
        x=request.POST['name']
        y=request.POST['email']
        d=Doctor.objects.get(name=x,email=y)
        return render(request,'warning.html',{'r':d})
    else:
        return render(request, 'adminhome.html')

def removedoct(request):
    if request.method=='POST':
        email=request.POST['email']
        d = Doctor.objects.get(email=email)
        b = d.email
        d.delete()
        send_mail('Removed', 'you removed from  Website',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(viewdoctor)
    else:
        return render(request, 'viewdoctor.html')


def warning(request):
    if request.method=='POST':
        email = request.POST['email']
        msg = request.POST['msg']
        send_mail('Warning Message', msg,
                  'settings.EMAIL_HOST_USER', [email], fail_silently=False)
        return redirect(profile)
    else:
         return render(request, 'warning.html')









def pharmreq(request):
    if request.method=='GET':
         d=Pharmacy.objects.filter(action='pending')
         return render(request,'pharmreq.html',{'r':d})
    else:
        return render(request,'adminhome.html')



def pharmaccept(request):
    if request.method=='POST':
        a = request.POST['name']
        d = Pharmacy.objects.get(pharmname=a)
        d.action='confirm'
        d.save()
        b = d.email
        send_mail('Account Created', 'Your request has been approved',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(pharmreq)
    else:
        return render(request,'adminhome.html')

def pharmreject(request):
    if request.method=='POST':
        a = request.POST['name']
        d = Pharmacy.objects.get(pharmname=a)
        b = d.email
        d.delete()

        send_mail('Account Not Created', 'Your request has not been approved',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(pharmreq)
    else:
        return render(request,'adminhome.html')

def viewpharmacy(request):
    if request.method=='GET':
         d=Pharmacy.objects.filter(action='confirm')
         return render(request,'viewpharmacy.html',{'r':d})
    else:
        return render(request,'adminhome.html')


def warningpharm(request):
    if request.method=='POST':
        x=request.POST['pharmname']
        y=request.POST['email']
        print(x,y)
        d=Pharmacy.objects.get(pharmname=x,email=y)
        return render(request,'warning.html',{'r':d})
    else:
        return render(request, 'adminhome.html')



def removepharm(request):
    if request.method=='POST':
        email=request.POST['email']
        d = Pharmacy.objects.get(email=email)
        b = d.email
        d.delete()
        send_mail('Removed', 'you removed from  Website',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(viewpharmacy)
    else:
        return render(request, 'viewpharmacy.html')




def deliveryreq(request):
    if request.method=='GET':
        d = Deliveryboy.objects.filter(action='pending')
        return render(request, 'deliveryreq.html', {'r': d})
    else:
        return render(request, 'adminhome.html')

def deliveryaccept(request):
    if request.method=='POST':
        a = request.POST['email']
        d = Deliveryboy.objects.get(email=a)
        d.action='confirm'
        d.save()
        b=d.email
        send_mail('Account Created', 'Your request has been approved',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(deliveryreq)
    else:
        return render(request,'adminhome.html')

def deliveryreject(request):
    if request.method=='POST':
        a = request.POST['email']
        d =Deliveryboy.objects.get(email=a)
        b=d.email
        d.delete()
        send_mail('Account Not Created', 'Your request has not been approved',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(deliveryreq)
    else:
        return render(request,'adminhome.html')

def viewdeliveryboy(request):
    if request.method=='GET':
         d=Deliveryboy.objects.filter(action='confirm')
         return render(request,'viewdeliveryboy.html',{'r':d})
    else:
        return render(request,'adminhome.html')



def warningdeliveryboy(request):
    if request.method=='POST':
        x=request.POST['name']
        y=request.POST['email']
        d=Deliveryboy.objects.get(name=x,email=y)
        return render(request,'warning.html',{'r':d})
    else:
        return render(request, 'adminhome.html')


def  removedeliveryboy(request):
    if request.method=='POST':
        email=request.POST['email']
        d = Deliveryboy.objects.get(email=email)
        b = d.email
        d.delete()
        send_mail('Removed', 'your removed from  Website',
                  'settings.EMAIL_HOST_USER', [b], fail_silently=False)
        return redirect(viewdeliveryboy)
    else:
        return render(request, 'viewdeliveryboy.html')



def district(request):
    if request.method=='POST':
        district = request.POST['district']
        if District.objects.filter(district=district).exists():
            d = District.objects.all()
            return render(request, 'district.html', {
                'error': 'District already exists','r':d
            })

        data=District.objects.create(district=district)
        data.save()
        return redirect(viewdistrict)
    else:
        return render(request,'district.html')

def districtupdate(request):
    if request.method=='POST':
        a = request.POST['district']
        d = District.objects.filter(name=a)
        return redirect(viewdistrict)
    else:
        return render(request,'adminhome.html')

def districtdelete(request):
    if request.method=='POST':
        a = request.POST['district']
        d =District.objects.filter(district=a)
        d.delete()
        return redirect(viewdistrict)
    else:
        return render(request,'adminhome.html')



def viewdistrict(request):

        d = District.objects.all()
        return render(request, 'district.html', {'r': d})


def department(request):
    if request.method=='POST':
        department = request.POST['department']
        if Department.objects.filter(department=department).exists():
            d = Department.objects.all()
            return render(request, 'department.html', {
                'error': 'Department already exists','r':d
            })

        data=Department.objects.create(department=department)
        data.save()
        return redirect(viewdepartment)
    else:
        return render(request,'district.html')

def departmentupdate(request):
    if request.method=='POST':
        a = request.POST['department']
        d = Department.objects.filter(name=a)
        return redirect(viewdepartment)
    else:
        return render(request,'adminhome.html')

def departmentdelete(request):
    if request.method=='POST':
        a = request.POST['department']
        d =Department.objects.filter(department=a)
        d.delete()
        return redirect(viewdepartment)
    else:
        return render(request,'adminhome.html')



def viewdepartment(request):
    d=Department.objects.all()
    return render(request,'department.html',{'r': d})





def doctprofile(request):
    if request.method == 'GET':
        a = request.session['doctid']
        data = Doctor.objects.filter(email=a)
        return render(request, 'doctprofile.html', {'r': data})
    else:
        return render(request, 'doctprofile.html')


def docteditprofile(request):
    if request.method=='POST':
        doctor = Doctor.objects.get(email=request.session['doctid'])
        doctor.name = request.POST['name']
        doctor.email = request.POST['email']
        doctor.district = request.POST['district']
        doctor.phno = request.POST['phno']
        doctor.dob = request.POST['dob']
        doctor.gender = request.POST['gender']
        doctor.address = request.POST['address']
        doctor.experience = request.POST['experience']
        doctor.department = request.POST['department']
        doctor.medregno=request.POST['medregno']
        doctor.consultfee=request.POST['consultfee']
        if 'photo' in request.FILES:
            doctor.photo = request.FILES['photo']
        if 'licensephoto' in request.FILES:
            doctor.licensephoto = request.FILES['licensephoto']
        doctor.save()
        return redirect(doctprofile)
    else:
        a = request.session['doctid']
        data = Doctor.objects.filter(email=a)
        district=District.objects.all()
        return render(request, 'docteditprofile.html', {'r': data,'district': district})

def doctchangepass(request):
    if  request.method == 'POST':
        email=request.POST['email']
        new_password = request.POST.get('newpassword')
        repeat_password = request.POST.get('repeatpassword')
        if repeat_password == new_password:
            Login.objects.filter(email=email).update(password=repeat_password)
            return redirect(profile)
        else:
            messages.info(request, 'password not match...')
            return render(request, 'doctchangepass.html')
    else:
        a = request.session['doctid']
        data = Doctor.objects.filter(email=a)
        return render(request, 'doctchangepass.html', {'r': data})



def pharmacyprofile(request):
    a=request.session['phid']
    data = Pharmacy.objects.filter(email=a)
    return render(request, 'pharmprofile.html', {'r': data})


def pharmeditprofile(request):
    if request.method=='POST':
        pharmacy = Pharmacy.objects.get(email=request.session['phid'])
        pharmacy.pharmname = request.POST['pharmname']
        pharmacy.ownername = request.POST['ownername']
        pharmacy.phno = request.POST['phno']
        pharmacy.email = request.POST['email']
        pharmacy.address = request.POST['address']
        pharmacy.district = request.POST['district']
        if 'photo' in request.FILES:
            pharmacy.photo = request.FILES['photo']
        if 'licensephoto' in request.FILES:
            pharmacy.licensephoto = request.FILES['licensephoto']
        pharmacy.save()
        return redirect(pharmacyprofile)
    else:
        a = request.session['phid']
        data = Pharmacy.objects.filter(email=a)
        district = District.objects.all()
        return render(request, 'pharmeditprofile.html', {'r': data,'district': district})

def pharmchangepass(request):
    if  request.method == 'POST':
        email = request.POST['email']
        new_password = request.POST.get('newpassword')
        repeat_password = request.POST.get('repeatpassword')
        if repeat_password == new_password:
            Login.objects.filter(email=email).update(password=repeat_password)
            return redirect(profile)
        else:
            messages.info(request, 'password not match...')
            return render(request, 'pharmchangepass.html')
    else:
        a = request.session['phid']
        data = Pharmacy.objects.filter(email=a)
        return render(request, 'pharmchangepass.html', {'r': data})


def deliveryboyprofile(request):
    a=request.session['delid']
    data = Deliveryboy.objects.filter(email=a)
    return render(request, 'deliveryboyprofile.html', {'r': data})

def deliveryeditprofile(request):
    if request.method=='POST':
        deliveryboy = Deliveryboy.objects.get(email=request.session['delid'])
        deliveryboy.name = request.POST['name']
        deliveryboy.email = request.POST['email']
        deliveryboy.dob = request.POST['dob']
        deliveryboy.phno = request.POST['phno']
        deliveryboy.gender = request.POST['gender']
        deliveryboy.district = request.POST['district']
        deliveryboy.address = request.POST['address']

        # Check and update License Photo only if a new one is uploaded
        if 'photo' in request.FILES:
            deliveryboy.photo = request.FILES['photo']


        if 'licensephoto' in request.FILES:
            deliveryboy.licensephoto = request.FILES['licensephoto']

        # Check and update ID Proof only if a new one is uploaded
        if 'idproof' in request.FILES:
            deliveryboy.idproof = request.FILES['idproof']

        # Don't forget to save the object at the end!
        deliveryboy.save()


        return redirect(deliveryboyprofile)
    else:
        a = request.session['delid']
        district=District.objects.all()
        data = Deliveryboy.objects.filter(email=a)
        return render(request, 'deliveryeditprofile.html', {'r': data,'district':district})


def deliverychangepass(request):
    if  request.method == 'POST':
        email = request.POST['email']
        new_password = request.POST.get('newpassword')
        repeat_password = request.POST.get('repeatpassword')
        if repeat_password == new_password:
            Login.objects.filter(email=email).update(password=repeat_password)
            return redirect(profile)
        else:
            messages.info(request, 'password not match...')
            return render(request, 'deliverychangepass.html')

    else:
        a = request.session['delid']
        data = Deliveryboy.objects.filter(email=a)
        return render(request, 'deliverychangepass.html', {'r': data})



def patientprofile(request):
    a=request.session['uid']
    data = Patient.objects.filter(email=a)
    return render(request,'patientprofile.html',{'r':data})

def patienteditprofile(request):
    if request.method=='POST':
        patient = Patient.objects.get(email=request.session['uid'])
        patient.name = request.POST['name']
        patient.email = request.POST['email']
        patient.dob = request.POST['dob']
        patient.phno = request.POST['phno']
        patient.gender = request.POST['gender']
        patient.age = request.POST['age']
        patient.location = request.POST['location']
        patient.district = request.POST['district']
        patient.bloodgroup = request.POST['bloodgroup']
        patient.address = request.POST['address']
        if 'photo' in request.FILES:
            patient.photo = request.FILES['photo']

        # Don't forget to save the object at the end!
        patient.save()

        return redirect(patientprofile)
    else:
        a = request.session['uid']
        data = Patient.objects.filter(email=a)
        district = District.objects.all()
        return render(request, 'patienteditprofile.html', {'r': data,'district':district})


def patientchangepass(request):
    if  request.method == 'POST':
        email=request.POST['email']
        oldpass=request.POST['oldpass']
        newpass=request.POST['newpass']
        Login.objects.filter(email=email).update(password=newpass)
        return redirect(patientprofile)
    else:
        a = request.session['uid']
        data = Patient.objects.filter(email=a)
        return render(request, 'patientchangepass.html', {'r': data})



def patientdoct(request):
    if request.method=='POST':

        name = request.POST.get('name')
        district = request.POST.get('district')
        department = request.POST.get('department')

        query = Q()

        if name:
            query &= Q(name=name)

        if district:
            query &= Q(district=district)

        if department:
            query &= Q(department=department)

        data1 = Doctor.objects.filter(query)

        data2 = District.objects.all()
        data3 = Department.objects.all()
        return render(request, 'patientdoct.html', {'doct': data1, 'dist': data2, 'dept': data3})
    else:
        data1=Doctor.objects.filter(action='confirm')
        data2=District.objects.all()
        data3=Department.objects.all()
        patient = Patient.objects.get(email=request.session['uid'])

        return render(request,'patientdoct.html',{'doct':data1,'dist':data2,'dept':data3,'patient':patient})


def patientdoctprofile(request):
    if request.method=='POST':
        name=request.POST['name']
        data=Doctor.objects.filter(name=name)
        return render(request,'patientdoctprofile.html',{'doct':data})



def appointment(request):
    if request.method=='POST':
        medregno=request.POST['medregno']
        data1=Doctor.objects.filter(medregno=medregno)
        a = request.session['uid']
        data2 = Patient.objects.filter(email=a)
        return render(request,'appointment.html',{'r1':data1,'r2':data2})
    else:
        return render(request,'appointment.html')




def booking(request):
    if request.method == 'POST':
        patient_email = request.session['uid']
        patient = Patient.objects.get(email=patient_email)
        doctor_id = request.POST['doctid']
        doctor = Doctor.objects.get(id=doctor_id)
        date = request.POST['date']
        time=request.POST['time']
        message = request.POST['message']

        Booking.objects.create(
            patient=patient,
            doctor=doctor,
            date=date,
            time=time,
            message=message,
            status='Pending'
        )

        return redirect(profile)
    else:
        return render(request, 'patienthome.html')


def doctviewbookreq(request):
    doctid = request.session['doctid']  # doctor email
    bookings = Booking.objects.select_related(
        'patient', 'doctor'
    ).filter(
        doctor__email=doctid,
        status='Pending'
    )
    doct=Doctor.objects.get(email=doctid)
    return render(request, 'doctviewbookreq.html', {'bookings': bookings,'r':doct})



def doctpatapprove(request):
    if request.method=='POST':
        a=request.session['doctid']
        doctor = Doctor.objects.get(email=a)
        b=request.POST['patientid']
        bookingid = request.POST['bookingid']
        Booking.objects.filter(
            id=bookingid,
            doctor_id=doctor.id,
            patient_id=b
        ).update(status='Confirm')
        c=Patient.objects.get(id=b)
        d=c.email


        send_mail(' Appointment Confirmed', 'your appointment is confirmed',
                  'settings.EMAIL_HOST_USER', [d], fail_silently=False)
        return redirect(doctviewbookreq)
    else:
        return render(request,'doctviewbookreq.html')


def doctpatreject(request):
    if request.method=='POST':
        a=request.session['doctid']
        doctor = Doctor.objects.get(email=a)
        b=request.POST['patientid']
        bookingid = request.POST['bookingid']
        Booking.objects.filter(
            id=bookingid,
            doctor_id=doctor.id,
            patient_id=b
        ).update(status='Reject')
        c = Patient.objects.get(id=b)
        d=c.email
        send_mail('Appointment Rejected', 'Your appointment is rejected',
                  'settings.EMAIL_HOST_USER', [d], fail_silently=False)
        return redirect(doctviewbookreq)
    else:
        return render(request,'doctviewbookreq.html')


def doctviewconfirmbooking(request):
    doctid = request.session['doctid']  # doctor email
    bookings = Booking.objects.select_related(
        'patient', 'doctor'
    ).filter(
        doctor__email=doctid,
        status='Confirm'
    )
    doct=Doctor.objects.get(email=doctid)
    return render(request, 'doctviewconfirmbooking.html', {'bookings': bookings,'r':doct    })


def doctpaymentcompleted(request):
    doctid = request.session['doctid']  # doctor email
    payments = Payment.objects.select_related('booking__patient', 'booking__doctor') \
        .prefetch_related('booking__prescription_set') \
        .filter(booking__doctor__email=doctid, booking__status='Payment Completed')
    doct=Doctor.objects.get(email=doctid)
    return render(request, 'doctpaymentcompleted.html', {'p': payments,'r':doct})

def doctviewpayment(request):
    doctid = request.session['doctid']  # doctor email
    payments = Payment.objects.select_related('booking__patient', 'booking__doctor').filter(
        booking__doctor__email=doctid)
    doct=Doctor.objects.get(email=doctid)
    return render(request, 'doctviewpayment.html', {'p': payments,'r':doct})




def patientbookingstatus(request):
    if request.method=='POST':
        bookingid=request.POST['bookingid']
        data = Booking.objects.filter(id=bookingid, status='Confirm')
        if list(data) == []:
            url = 'patientbookingstatus'
            msg = '''<script>alert('Payment not allowed.. your in processing')
                       window.location='%s'</script>''' % (url)
            return HttpResponse(msg)
        else:

            data = Booking.objects.get(id=bookingid)

            return render(request, 'confirmpayment.html', {'r': data})

    else:
        a = request.session['uid']
        b = Patient.objects.get(email=a)
        data = Booking.objects.filter(patient=b)
        patient = Patient.objects.get(email=request.session['uid'])

        return render(request, 'patientbookingstatus.html', {'r': data,'patient': patient})




def confirmpayment(request):
    if request.method=='POST':
        amount=request.POST['amount']
        bookingid=request.POST['bookingid']



        a=amount
        amount=int(amount)*100

        request.session['amount'] = amount

        request.session['bookingid'] = bookingid
        order_currency = 'INR'
        client = razorpay.Client(
            auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))

        return render(request, "pay.html", {'r': amount,'a':a})



def success(request):
    bookingid=request.session['bookingid']
    patientemail=request.session['uid']
    patient=Patient.objects.get(email=patientemail)
    bookingid = Booking.objects.get(id=bookingid)
    Payment.objects.create(booking=bookingid)
    bookingid = request.session['bookingid']
    Booking.objects.filter(id=bookingid).update(status='Payment Completed')
    return redirect(patientbookingstatus)




def addmedicine(request):
    if request.method=='POST':
        email=request.session['phid']
        pharmacy = Pharmacy.objects.get(email=email)
        dosage = request.POST['dosage']
        generic_name = request.POST['generic_name']
        medname = request.POST['medname']
        price = request.POST['price']
        stock = request.POST['stock']
        medicine_image = request.FILES['medicine_image']
        expiry_date = request.POST['expiry_date']

        data = Medicine.objects.create(medname=medname,  generic_name=generic_name, price=price,  dosage=dosage, stock=stock, medicine_image=medicine_image, expiry_date=expiry_date,  pharmacy=pharmacy)
        data.save()
        return redirect(viewmedicine)
    else:
        pharmacy = Pharmacy.objects.get(email=request.session['phid'])
        return render(request,'addmedicine.html',{'r':pharmacy})


def viewmedicine(request):
    if request.method=='POST':
        id=request.POST['id']
        data = Medicine.objects.filter(id=id)
        return render(request,'updatemedicine.html',{'r':data})
    else:
        pharmacy = Pharmacy.objects.get(email=request.session['phid'])
        data = Medicine.objects.filter(pharmacy_id=pharmacy)
        return render(request,'viewmedicine.html',{'r':data,'a':pharmacy})


def updatemedicine(request):
    if request.method == 'POST':
        id = request.POST['id']

        # 1. Fetch the specific medicine object
        medicine = Medicine.objects.get(id=id)

        # 2. Update the text fields
        medicine.medname = request.POST['medname']
        medicine.generic_name =request.POST['generic_name']
        medicine.price = request.POST['price']
        medicine.dosage = request.POST['dosage']
        medicine.stock = request.POST['stock']
        medicine.expiry_date = request.POST['expiry_date']

        # 3. Handle the image: Only update if a new one is uploaded
        if 'medicine_image' in request.FILES:
            medicine.medicine_image = request.FILES['medicine_image']
        # If 'medicine_image' is NOT in request.FILES, the old value remains untouched.

        # 4. Use .save() instead of .update()
        medicine.save()

        return redirect(viewmedicine)
    else:
        return render(request, 'updatemedicine.html')

def deletemedicine(request):
    if request.method=='POST':
        id = request.POST['id']
        Medicine.objects.filter(id=id).delete()
        return redirect(viewmedicine)
    else:
        return render(request,'viewmedicine.html')


def prescription(request):
    if request.method=='POST':
        bookingid = request.POST['bookingid']
        booking = Booking.objects.get(pk=bookingid)
        return render(request, 'prescriptionform.html',{'booking':booking})
    else:
        return render(request,'prescriptionform.html')


def prescriptionadd(request):
    if request.method=='POST':
        booking = Booking.objects.get(pk=request.POST['bookingid'])
        weight=request.POST['weight']
        date=request.POST['date']
        medname = request.POST['medname']
        medschedule = request.POST['medschedule']
        meddays = request.POST['meddays']
        refills = request.POST['refills']
        Prescription.objects.create( booking=booking,date=date, weight=weight, medicinename=medname, schedule=medschedule, days=meddays ,refills=refills ).save()

        return redirect(doctpaymentcompleted)

def prescriptionview(request,d):
        bookingid = d
        print(bookingid)
        presbooking = Prescription.objects.filter(booking=bookingid)
        return render(request,'prescription.html',{'presbooking':presbooking})

def patientmedicine(request):
    data=Pharmacy.objects.all()
    patient = Patient.objects.get(email=request.session['uid'])
    return render(request,'patientmedicine.html',{'r':data,'patient':patient})


def pharmdetails(request,d):
    if request.method=='POST':
        pharmacy = Pharmacy.objects.get(pk=d)
        patient = Patient.objects.get(email=request.session['uid'])
        prescription=request.FILES['prescription']
        notes = request.POST.get('notes')
        date = datetime.datetime.now()
        PatientPrescription.objects.create(patient=patient, pharmacy=pharmacy, prescriptionphoto=prescription, note=notes, date=date).save()
        return redirect(medicinestatus)
    else:
        pharm=Pharmacy.objects.get(pk=d)
        return render(request,'pharmdetails.html',{'pharmacy':pharm})



def medicineconfirmpayment(request,d, dd):
        request.session['dd'] = dd
        amount = d * 100
        order_currency = 'INR'
        client = razorpay.Client(
            auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))
        return render(request, "medicineconfirmpayment.html", {'amount': amount, 'd': d})


def medicinesuccess(request):
    patientprescriptionid = request.session['dd']

    PatientPrescription.objects.filter(id=patientprescriptionid).update(status='Order Placed')


    # 2. Fetch all billing items for this prescription
    bill_items = Billing.objects.filter(patientprescription_id=patientprescriptionid)

    # 3. Loop through items and decrement stock
    for item in bill_items:
        # We use F() expressions to avoid race conditions (atomic updates)
        Medicine.objects.filter(
            medname=item.medicinename,
            pharmacy=item.patientprescription.pharmacy  # Ensure it's the right pharmacy's stock
        ).update(stock=F('stock') - item.qty)


    return render(request, "paymentsuccess.html")



def pharmmedicinebooking(request):
    pharmacy = Pharmacy.objects.get(email=request.session['phid'])
    data=PatientPrescription.objects.filter(pharmacy=pharmacy,status='pending')
    return render(request, 'pharmmedicinebooking.html', {'data': data})

def pharmconfirmbooking(request):
    if request.method=='POST':
        pharmacy = Pharmacy.objects.get(email=request.session['phid'])
        patient=request.POST['patientid']
        pharmid=request.POST['pharmid']
        patient = Patient.objects.get(id=patient)
        PatientPrescription.objects.filter(
            pharmacy=pharmacy,
            patient=patient,
            id=pharmid
        ).update(status='Confirm')
        c=patient.email
        send_mail('Order Confirmed', 'Your medicine order is confirmed',
                  'settings.EMAIL_HOST_USER', [c], fail_silently=False)
        return redirect(pharmmedicinebooking)
    else:
        pharmacy=Pharmacy.objects.get(email=request.session['phid'])
        # Filter for multiple statuses using __in
        # This gets all prescriptions where status is either 'Confirm' OR 'billed'
        data = PatientPrescription.objects.filter(
            pharmacy=pharmacy,
            status__in=['Confirm', 'billed']
        ).order_by('-date')  # Optional: show newest first
        return render(request, 'pharmconfirmbooking.html', {'data': data})



def pharmremovebooking(request):
    if request.method=='POST':
        pharmacy = Pharmacy.objects.get(email=request.session['phid'])
        patient=request.POST['patientid']
        pharmid=request.POST['pharmid']
        patient = Patient.objects.get(id=patient)
        PatientPrescription.objects.filter(
            pharmacy=pharmacy,
            patient=patient,
            id=pharmid
        ).update(status='Reject')
        c=patient.email
        send_mail(' Order Rejected', 'Your medicine order is Rejected',
                  'settings.EMAIL_HOST_USER', [c], fail_silently=False)
        return redirect(pharmmedicinebooking)
    else:
        pharmacy=Pharmacy.objects.get(email=request.session['phid'])
        # Filter for multiple statuses using __in
        # This gets all prescriptions where status is either 'Confirm' OR 'billed'
        data = PatientPrescription.objects.filter(
            pharmacy=pharmacy,
            status__in=['Confirm', 'billed']
        ).order_by('-date')  # Optional: show newest first
        return render(request, 'pharmconfirmbooking.html', {'data': data})


def billing(request, d):
    prescription = PatientPrescription.objects.get(pk=d)

    if request.method == "POST":
        # Extract lists from the form
        med_names = request.POST.getlist('medname[]')
        quantities = request.POST.getlist('medqty[]')
        unit_prices = request.POST.getlist('medprice[]')

        # Calculate Grand Total for the 'totaldue' field
        grand_total = 0
        for q, p in zip(quantities, unit_prices):
            grand_total += int(float(q) * float(p))

        # Save each medicine as a row in the Billing table
        for name, qty, price in zip(med_names, quantities, unit_prices):
            line_total = int(float(qty) * float(price))

            Billing.objects.create(
                patientprescription=prescription,
                medicinename=name,
                qty=int(qty),
                unitprice=int(float(price)),
                total=line_total,
                totaldue=grand_total,  # Total bill amount
                date=timezone.now().date(),
                # Note: 'payment' is not in the Billing model fields provided,
                # but typically you'd update prescription status here:
            )
        prescription.status = 'billed'
        prescription.save()

        return redirect(pharmconfirmbooking)  # Replace with your success page

    medicines = Medicine.objects.filter(pharmacy=prescription.pharmacy)
    return render(request, 'billingform.html', {
        'data': prescription,
        'medicines': medicines
    })

def medicinestatus(request):
    patient_email = request.session.get('uid')
    patient = Patient.objects.get(email=patient_email)

    # This fetches all prescriptions AND their related bills in just 2 queries
    data = PatientPrescription.objects.filter(
        patient=patient
    ).prefetch_related('bills').order_by('-date')

    return render(request, 'medicinestatus.html', {'data': data,'patient':patient})

def viewbill(request, d):
    patientprescriptionid = d
    data = Billing.objects.filter(patientprescription =patientprescriptionid )
    return render(request, 'viewbill.html', {'data': data})


def pharmorderassigning(request):
    # 1. Get the logged-in pharmacy
    pharmacy = Pharmacy.objects.get(email=request.session['phid'])

    # 2. Get prescriptions for this pharmacy
    data = PatientPrescription.objects.filter(
        Q(status='Order Placed') | Q(status='Out for delivery') | Q(status='Delivered'),
        pharmacy=pharmacy
    ).prefetch_related('bills').order_by('-date')
    # 3. Get delivery boys who are 'Free' and approved (action='Approved')
    # If your Deliveryboy model isn't linked to a Pharmacy, it gets all of them.
    delivery_boys = Deliveryboy.objects.filter(action='confirm', work_status='Free')

    context = {
        'data': data,
        'count': data.count(),
        'delivery_boys': delivery_boys
    }

    return render(request, 'pharmorderassigning.html', context)


def assigndeliveryboy(request):
    if request.method =='POST':
        deliverboyname = request.POST['deliveryboyname']
        orderid = request.POST['orderid']
        data = PatientPrescription.objects.get(pk=orderid)
        data.deliveryboy=deliverboyname
        data.status='Out for delivery'
        data.save()
        try:
            d=Deliveryboy.objects.get(name=deliverboyname)
            d.work_status='Busy'
            d.save()
        except Exception as e:
            print(e)
            messages.error(request,'Delivery Boy Doesnot Exist')
            return redirect(pharmmedicinebooking)
        messages.success(request,f'The order has been assigned for {deliverboyname}')
        return redirect(pharmorderassigning)


def deliveryorders(request):
    if 'delid' in request.session:
        delid = request.session['delid']
        delivery_boy = Deliveryboy.objects.get(email=delid)

        # Use filter instead of get to support multiple orders
        # We filter by the name (as per your model logic)
        orders = PatientPrescription.objects.filter(deliveryboy=delivery_boy.name)

        return render(request, 'deliveryorders.html', {
            'orders': orders,
            'delivery_boy': delivery_boy
        })
    else:
        return redirect(login)

def deliveryboyprescription(request, d):
    patientprescriptionid = d
    data = Billing.objects.filter(patientprescription=patientprescriptionid)
    return render(request, 'deliveryboyprescription.html', {'data': data})

def delivered(request, d):
    data = PatientPrescription.objects.get(pk=d)
    data.status = 'Delivered'
    data.save()
    delivery = Deliveryboy.objects.get(email=request.session['delid'])
    delivery.work_status = 'Free'
    delivery.save()
    messages.success(request, 'You Have delivered the order.now you are Free')
    return redirect(deliveryorders)


def reportdoctor(request):
    stats = Doctor.objects.annotate(
        total_bookings=Count('booking')
    ).filter(total_bookings__gt=0).order_by('-total_bookings')

    # Preparing data for the Chart.js script
    labels = [doc.name for doc in stats]
    counts = [doc.total_bookings for doc in stats]

    context = {
        'stats': stats,
        'labels': labels,
        'counts': counts,
        'top_doctor': stats.first(),
        # General counts for other metrics
        'patient_count': Patient.objects.count(),
        'pharmacy_count': Pharmacy.objects.count(),
        'medicine_count': Medicine.objects.count(),
    }
    return render(request,'reportdoctor.html',{'context':context})



def reportpharm(request):
    # We group by the pharmacy associated with the prescription in the billing record
    pharm_stats = (
        Billing.objects.values('patientprescription__pharmacy__pharmname')
        .annotate(order_count=Count('id'))
        .order_by('-order_count')
    )

    # Prepare data for the Chart (Top 6)
    labels = [item['patientprescription__pharmacy__pharmname'] for item in pharm_stats[:6]]
    counts = [item['order_count'] for item in pharm_stats[:6]]

    # Prepare data for the Table
    stats = []
    for item in pharm_stats:
        stats.append({
            'name': item['patientprescription__pharmacy__pharmname'],
            'total_bookings': item['order_count']
        })

    # Note: I removed the extra 'context' nesting to make template access cleaner
    context = {
        'labels': labels,
        'counts': counts,
        'stats': stats,
        'top_performer': stats[0] if stats else None
    }

    return render(request, 'reportpharm.html', context)

def feedback(request):
    if request.method == 'POST':
        patient = Patient.objects.get(email=request.session['uid'])
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        message = request.POST['message']
        Feedback.objects.create( patient=patient, name=name, email=email, phone=phone, message=message)
        return redirect(viewfeedback)
    else:
        patient = Patient.objects.get(email=request.session['uid'])
        return render(request,'feedback.html',{'r':patient})

def viewfeedback(request):
    patient = Patient.objects.get(email=request.session['uid'])
    data = Feedback.objects.filter(patient=patient)
    return render(request,'viewfeedback.html',{'r':patient,'data':data})

def adminviewfeedback(request):
    data = Feedback.objects.all()
    return render(request,'adminviewfeedback.html',{'r':data})


from django.utils.crypto import get_random_string


def forgotpass(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        user_obj = None
        role = None

        # 1. Check which table the email belongs to
        if Patient.objects.filter(email=email).exists():
            user_obj = Patient.objects.get(email=email)
            role = 'patient'
        elif Doctor.objects.filter(email=email).exists():
            user_obj = Doctor.objects.get(email=email)
            role = 'doctor'
        elif Deliveryboy.objects.filter(email=email).exists():
            user_obj = Deliveryboy.objects.get(email=email)
            role = 'deliveryboy'
        # --- NEW CODE FOR PHARMACY ---
        elif Pharmacy.objects.filter(email=email).exists():
            user_obj = Pharmacy.objects.get(email=email)
            role = 'pharmacy'

        if not user_obj:
            messages.info(request, "Email ID not registered with any account")
            return redirect('forgotpass')

        # 2. Generate token and save
        token = get_random_string(length=4, allowed_chars='0123456789')

        reset_params = {'token': token}
        reset_params[role] = user_obj  # Sets pharmacy=user_obj dynamically
        PasswordReset.objects.create(**reset_params)

        # 3. Send Email
        reset_link = f'http://127.0.0.1:8000/reset/{token}'
        subject = 'Reset Your Password'
        message = f'Hello, click the link to reset your password: {reset_link}'

        try:
            send_mail(subject, message, settings.EMAIL_HOST_USER, [email], fail_silently=False)
            messages.success(request, "Reset link sent to your email!")
        except Exception:
            messages.info(request, "Failed to send email. Check your connection.")
            return redirect('forgotpass')

    return render(request, 'forgotpass.html')

def reset_password(request, token):
    try:
        # 1. Fetch the reset record
        password_reset = PasswordReset.objects.get(token=token)

        # 2. Identify user type and get email
        target_email = None
        if password_reset.patient:
            target_email = password_reset.patient.email
        elif password_reset.doctor:
            target_email = password_reset.doctor.email
        elif password_reset.deliveryboy:
            target_email = password_reset.deliveryboy.email
        # --- NEW CODE FOR PHARMACY ---
        elif password_reset.pharmacy:
            target_email = password_reset.pharmacy.email

        if request.method == 'POST':
            new_password = request.POST.get('newpassword')
            repeat_password = request.POST.get('cpassword')

            if repeat_password == new_password:
                # 3. Update the global Login table
                Login.objects.filter(email=target_email).update(password=new_password)

                # 4. Update specific models (including Pharmacy)
                if password_reset.patient:
                    password_reset.patient.password = new_password
                    password_reset.patient.save()
                elif password_reset.doctor:
                    password_reset.doctor.password = new_password
                    password_reset.doctor.save()
                elif password_reset.deliveryboy:
                    password_reset.deliveryboy.password = new_password
                    password_reset.deliveryboy.save()
                # --- NEW CODE FOR PHARMACY ---
                elif password_reset.pharmacy:
                    password_reset.pharmacy.password = new_password
                    password_reset.pharmacy.save()

                # 5. Delete token
                password_reset.delete()
                messages.success(request, "Password reset successfully!")
                return redirect('login')
            else:
                messages.info(request, "Passwords do not match!")

    except PasswordReset.DoesNotExist:
        return HttpResponse("This reset link is invalid or has already been used.")

    return render(request, 'reset.html', {'token': token})


def logout(request):
    if 'uid' in request.session or 'delid' in request.session or 'phid' in request.session or 'doctid' in request.session or 'aid' in request.session:
        request.session.flush()
        return redirect(login)
    else:
        return redirect(login)


