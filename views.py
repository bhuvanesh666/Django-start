from django.shortcuts import render

def home(request):
    return render(request,'home.html')  

def about(request):
    return render(request,'about.html') 

def getdata(request):
    name = request.GET["name"]
    age = request.GET["age"]
    print(name,age)
    d={"name": name, "age": age}
    return render(request,"home.html",d)

def postdata(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        d={"name": name, "age": age}
        return render(request,'home.html',d)
    
    return render(request,'contact.html')

