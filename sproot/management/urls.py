
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from .views import AdminLogin, AdminDashboard, AddCourse, AddLesson, EditCourse, DeleteCourse

app_name = 'management'

urlpatterns = [
    path('admin-login/', AdminLogin.as_view(), name='admin-login'),

    path('admin-dashboard/', AdminDashboard, name='dashboard'),

    path('add-course/', AddCourse, name='add-course'),

    path(
        'course/<int:course_id>/add-lesson/',
        AddLesson,
        name='add_lesson'
    ),
    path('edit-course/<int:course_id>/', EditCourse, name='edit_course'),
    path('delete-course/<int:course_id>/', DeleteCourse, name='delete_course')
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
