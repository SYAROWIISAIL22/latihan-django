from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

USER_DATA = {
    "username" : "240304018",
    "password" : "240304018"
}
def home(request):
    return render(request,"themes/home.html")

def login_view (request):
    message =""
    if request.method == "POST":
        username = request.POST.get("username","").strip()
        password = request.POST.get("password","")

        if username.lower() == USER_DATA["username"].lower() and password == USER_DATA["password"]:
            return render (request,"themes/home.html")
        else :
            message = "Username atau password salah!"
        return HttpResponse(message)
    return render(request, "themes/login.html")