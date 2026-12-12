from django.urls import path
from .views import Main, CourseDetail,LessonDetail, MarkLessonComplete

urlpatterns = [
    path('', Main, name='main'),
    path('course/<int:course_id>/', CourseDetail, name='course_detail'),
    path('course/<int:course_id>/lesson/<int:lesson_id>/', LessonDetail, name='lesson_detail'),
    path(
        'course/<int:course_id>/lesson/<int:lesson_id>/complete/',
        MarkLessonComplete,
        name='mark_lesson_complete'
    ),
]
