from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('attendance/<int:subject_id>/', views.mark_attendance, name='mark_attendance'),
    path('report/', views.report, name='report'),
    path('export/report/', views.export_report, name='export_report'),
    path('logout/', views.logout_view, name='logout'),
]
