from django.shortcuts import render , HttpResponse , redirect
from owais.models import Contact , Project , Skill , SkillCategory,Education , About ,Home , PortfolioName
from django.contrib import messages

# Create your views here.

def index(request):
    portfolio_name = PortfolioName.objects.first()
    home_info = Home.objects.first()
    about_info = About.objects.first()
    projects = Project.objects.all()
    skill_categories = SkillCategory.objects.all().order_by('order')
    education_items = Education.objects.all().order_by('order')
    context = {
        'name' : portfolio_name,
        'home': home_info,
        'projects': projects,
        'skill_categories': skill_categories,
        'education_items': education_items,
        'about': about_info,
    }
    return render(request, "index.html", context)

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        contact_entry = Contact(name=name, email=email, message=message)
        contact_entry.save()
        messages.success(request, "Message sent successfully!")

        
        return redirect("owais") 

    