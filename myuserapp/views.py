from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from . models import student
# Create your views here.

def homepage(request):
    return render(request,"home.html")

def aboutpage(request):
    return render(request,"about.html")

def contactpage(request):
    return render(request,"contact.html")
#  Session data creation 

def SaveSessionData(request):
    request.session['username']='Rohit' 
    return HttpResponse('Session created')

# Session fetching

def getsession(request):
    if request.session.has_key('username'):
        msg=request.session['username']
        return HttpResponse(msg)
    else:
        return HttpResponse('Session variable not found')
    
# Session Deletion
def removeSession(request):
    del request.session['username']  
    return HttpResponse('Session removed')                  

def collection(request):
    return render(request,"collection.html")

def loginpage(request):
    return render(request,'login.html')

def loginprocess(request):
    txt1=request.POST['email']
    request.session['myemail']=txt1
    subject='Mail from your Project'
    message='Hello '
    email_form=settings.EMAIL_HOST_USER
    recipient_list=['ry@gmail.com',]
    send_mail(subject,message,email_form,recipient_list)
    return HttpResponse('Mail sent')
    return redirect(dashboard)

def dashboard(request):
    if request.session.has_key('myemail'):
       return render(request,'dashboard.html')
    else:
        return redirect(loginpage)
    
def logout(request):
    del request.session['myemail']
    return redirect(loginpage)    

def contactprocess(request):
    a = int(request.POST["txt1"])
    b = int(request.POST["txt2"])
    c = int(request.POST["txt3"])
    d = int(request.POST["txt4"])
    e = int(request.POST["txt5"])

    f= a + b +c +d + e
    per=(f/500)*100
    msg = "A value is"," ",a, "B value is "," ",b,"C value is"," ", c,"D value is"," ", d," Evalue is"," ", e,"Percent is ",per,"F value is ",f
    g=""
    if per>90 :
        g="Your grade is A"
    elif(per>70 and per<90):
        g="Your grade is B"
    elif(per>50 and per>70):
        g="your grade is c"
    elif(per>30 and per>50):
        g="Your grade  ade is D"
    else:
        g="You are fail"                
    return render(request,'ans.html',{'mya':a,'myb':b,'myc':c,'myd':d,'mye':e,'myf':f,'myg':g,'myper':per})



#  Email sending program with django

def mailSendprocess(request):

    Subject=request.POST['txt7']
    Message=request.POST['txt6']
    email_from=settings.EMAIL_HOST_USER
    recipient_list=[request.POST['txt8']]
    email_from=settings.EMAIL_HOST_USER
    send_mail(Subject,Message,email_from,recipient_list)
    return HttpResponse('Mail sent')

def emaildemo(request):
    return render(request,'emaildemo.html')


def signup(request):
    return render(request,'signup.html')

def signupprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    student.objects.create(name=txt1,mobile=txt2,email=txt3,address=txt4)

    Subject='Sign up'
    Message='Signup sucessfull'
    email_from=settings.EMAIL_HOST_USER
    recipient_list=[request.POST['txt3']]
    send_mail(Subject,Message,email_from,recipient_list)

    Subject='Alert'
    Message='Someone signed up'
    email_from=settings.EMAIL_HOST_USER
    recipient_list=['r@gmail.com']
    send_mail(Subject,Message,email_from,recipient_list)
    return HttpResponse('Thank you for signup')

def display_student(request):
    studentlist=student.objects.all()
    return render(request,'display-student.html',{'student':studentlist})

def delete_student(request,id):
    student.objects.get(id=id).delete()
    return redirect('/display-student/')
