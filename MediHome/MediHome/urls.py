"""
URL configuration for MediHome project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from MediHomeApp import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    # path('',views.home),
    path('homedoctor',views.homedoctor),
    path('homecontact',views.homecontact),
    path('doctreg',views.doctreg),
    path('patientreg',views.patientreg),
    path('deliveryreg',views.deliveryreg),
    path('pharmacyreg',views.pharmacyreg),
    path('login',views.login),
    path('forgotpass',views.forgotpass),
    path('',views.profile),
    path('doctreq',views.doctreq),
    path('pharmreq',views.pharmreq),
    path('deliveryreq',views.deliveryreq),
    path('doctaccept',views.doctaccept),
    path('doctreject',views.doctreject),
    path('viewdoctor',views.viewdoctor),

    path('warning',views.warning),
    path('warningdoct',views.warningdoct),
    path('removedoct',views.removedoct),

    path('pharmaccept',views.pharmaccept),
    path('pharmreject',views.pharmreject),
    path('viewpharmacy',views.viewpharmacy),

    path('warningpharm',views.warningpharm),
    path('removepharm', views.removepharm),

    path('deliveryaccept',views.deliveryaccept),
    path('deliveryreject',views.deliveryreject),
    path('viewdeliveryboy',views.viewdeliveryboy),
    path('warningdeliveryboy',views.warningdeliveryboy),
    path('removedeliveryboy',views.removedeliveryboy),

    path('district',views.district),
    path('viewdistrict',views.viewdistrict),
    path('districtupdate',views.districtupdate),
    path('districtdelete',views.districtdelete),

    path('department',views.department),
    path('viewdepartment',views.viewdepartment),
    path('departmentupdate',views.departmentupdate),
    path('departmentdelete',views.departmentdelete),


    path('doctprofile',views.doctprofile),
    path('docteditprofile',views.docteditprofile),
    path('doctchangepass',views.doctchangepass),


    path('pharmacyprofile',views.pharmacyprofile),
    path('pharmeditprofile',views.pharmeditprofile),
    path('pharmchangepass',views.pharmchangepass),

    path('deliveryboyprofile',views.deliveryboyprofile),
    path('deliveryeditprofile', views.deliveryeditprofile),
    path('deliverychangepass',views.deliverychangepass),



    path('patientprofile',views.patientprofile),
    path('patienteditprofile',views.patienteditprofile),
    path('patientchangepass',views.patientchangepass),


    path('patientdoct',views.patientdoct),
    path('patientdoctprofile',views.patientdoctprofile),
    path('patientmedicine',views.patientmedicine),
    path('pharmdetails/<int:d>',views.pharmdetails),
    path('pharmconfirmbooking',views.pharmconfirmbooking),
    path('pharmremovebooking',views.pharmremovebooking),
    path('billing/<int:d>',views.billing),
    path('medicinestatus',views.medicinestatus),
    path('viewbill/<int:d>',views.viewbill),
    path('pharmorderassigning',views.pharmorderassigning),


    path('medicineconfirmpayment/<int:d>/<int:dd>',views.medicineconfirmpayment),
    path('medicinesuccess/',views.medicinesuccess),
    path('reset/<token>', views.reset_password),

    path('pharmmedicinebooking',views.pharmmedicinebooking),
    path('assigndeliveryboy',views.assigndeliveryboy),
    path('deliveryorders',views.deliveryorders),
    path('deliveryboyprescription/<int:d>',views.deliveryboyprescription),
    path('delivered/<int:d>',views.delivered),


    path('appointment',views.appointment),
    path('booking',views.booking),
    path('doctviewbookreq',views.doctviewbookreq),
    path('doctpatapprove',views.doctpatapprove),
    path('doctpatreject',views.doctpatreject),
    path('doctviewconfirmbooking',views.doctviewconfirmbooking),
    path('doctpaymentcompleted',views.doctpaymentcompleted),
    path('doctviewpayment',views.doctviewpayment),


    path('patientbookingstatus',views.patientbookingstatus),
    path('confirmpayment',views.confirmpayment),
    path('success',views.success),


    path('addmedicine',views.addmedicine),
    path('viewmedicine',views.viewmedicine),
    path('updatemedicine',views.updatemedicine),
    path('deletemedicine',views.deletemedicine),


    path('prescription',views.prescription),
    path('prescriptionadd',views.prescriptionadd),
    path('prescriptionview/<int:d>',views.prescriptionview),

    path('feedback',views.feedback),
    path('viewfeedback',views.viewfeedback),

    path('adminviewfeedback',views.adminviewfeedback),

    path('reportdoctor',views.reportdoctor),
    path('reportpharm',views.reportpharm),
    path('logout',views.logout),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)