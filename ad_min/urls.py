from django.conf import settings
from django.urls import path
from ad_min import views
from django.conf.urls.static import static


urlpatterns = [

    # home page......................

    path('', views.home, name='home'),

#     # Admin login and logout.......................

    path('adminlogin/', views.adminlogin, name='adminlogin'),
    path('adminlogout/', views.adminlogout, name='logout'),

     # admin home..........................

    path('adminhome/', views.adminhome, name='adminhome'),


#     # admin requirements...................................................

    path('requirements/',views.requirements, name='requirements'),

# #    approval 

    path('initializationapprove/', views.initializationapprove, name='initializationapprove'),
    path('optimizationapprove/', views.optimizationapprove, name='optimizationapprove'),
    path('finalizationapprove/', views.finalizationapprove, name='finalizationapprove'),
    path('evaluationapprove/', views.evaluationapprove, name='evaluationapprove'),


#   report 

    path('initializationmanage/', views.initializationmanage, name='initializationmanage'),
    path('optimizationmanage/', views.optimizationmanage, name='optimizationmanage'),
    path('finalizationmanage/', views.finalizationmanage, name='finalizationmanage'),
    path('evaluationmanage/', views.evaluationmanage, name='evaluationmanage'),

  

#     #manage status...............................................

    path('managestatus/', views.managestatus, name='managestatus'),

    # admin approve and reject.......................................

    path('approve/<int:id>/', views.approve, name='approve'),
    path('reject/<int:id>/', views.reject, name='reject'),

#     # generate report .............................................

    path('final_report/<str:project_id>/', views.final_report, name='final_report'),



 ]

urlpatterns += static(settings.MEDIA_URL,document_root=settings
 .MEDIA_ROOT)