from django.contrib import admin
from .models import Contact
from .models import Project
from .models import SkillCategory
from .models import Skill ,Education,About ,Home , PortfolioName
# Register your models here.


admin.site.register(Project)
admin.site.register(Contact)
admin.site.register(Skill)
admin.site.register(SkillCategory)
admin.site.register(Education)
admin.site.register(About)
admin.site.register(Home)
admin.site.register(PortfolioName)
