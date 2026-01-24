from django.db import models

# Create your models here.
class PortfolioName(models.Model):
    portfolio_name = models.CharField(max_length=50)
    def __str__(self):
        return self.portfolio_name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    
    def __str__(self):
        return self.name
    
class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon_name = models.CharField(max_length=50, default="layout", help_text="Lucide icon name (e.g., layout, smartphone, shopping-bag)")
    source_code_link = models.URLField(blank=True, null=True)
    view_live_link = models.URLField(blank=True, null=True)
    color_hex = models.CharField(max_length=20, default="var(--accent)", help_text="Optional: CSS color for the icon")
    order = models.IntegerField(default=0)

    def __clstr__(self):
        return self.title
    

class SkillCategory(models.Model):
    name = models.CharField(max_length=200)
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    

class Education(models.Model):
    degree = models.CharField(max_length=200) # e.g., B.Tech in CS
    institute = models.CharField(max_length=200) # e.g., Invertis University
    year_range = models.CharField(max_length=50) # e.g., 2023 - Present
    result = models.CharField(max_length=50) # e.g., CGPA: 7.5 or 77%
    coursework = models.TextField(blank=True, null=True) # For the small text at bottom
    order = models.IntegerField(default=0) # To keep the latest education on top

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.degree
    
class About(models.Model):
    about_heading = models.CharField(max_length=200)
    short_description = models.TextField(help_text="The main paragraph about your degree and understanding.")
    extra_details = models.TextField(help_text="The second paragraph about tech community and hobbies.")
    # Optional: You can even store your profile title here
    specialization = models.CharField(max_length=100, default="Computer Science Specialisation with Artificial Intelligence")

    class Meta:
        verbose_name_plural = "About Me"

    def __str__(self):
        return "My Professional Bio"


class Home(models.Model):
    badge_text = models.CharField(max_length=100, default="Computer Science (A.I) Student")
    main_title_white = models.CharField(max_length=200, default="Building the Future")
    main_title_gradient = models.CharField(max_length=200, default="with Intelligence")
    description = models.TextField()
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    resume_file = models.FileField(upload_to='resume/', blank=True, null=True)

    class Meta:
        verbose_name_plural = "Home Section"

    def __str__(self):
        return "Home Section Content"