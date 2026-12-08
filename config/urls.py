from django.contrib import admin
from django.urls import path, include


urlpatterns = [

    path('admin/', admin.site.urls),

    # Member 2 - Resume, ATS, Skills, Projects, Experience
    path('', include('accounts.urls')),

    # Existing resume module
    path('', include('resume_analysis.urls')),

    # Member 1 - AI Interview
    path('interview/', include('interview_prep.urls')),

]