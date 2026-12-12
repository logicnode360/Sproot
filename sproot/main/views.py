
from django.shortcuts import render, get_object_or_404, redirect

from management.models import Course, Lesson
from .models import LessonProgress
import markdown
from django.utils import timezone

from django.contrib.auth.decorators import login_required

from django.views.decorators.http import require_POST

@login_required
def Main(request):
    courses = Course.objects.filter(status='published').order_by('-created_at')

    return render(request, 'main/index.html', {
        'courses': courses,
    })

@login_required
def CourseDetail(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    lessons = Lesson.objects.filter(
        course=course
    ).order_by('order')

    return render(request, 'main/course_detail.html', {
        'course': course,
        'lessons': lessons,
    })


@login_required
def LessonDetail(request, course_id, lesson_id):
    course = get_object_or_404(Course, id=course_id)

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        course=course
    )

    previous_lesson = Lesson.objects.filter(
        course=course,
        order__lt=lesson.order
    ).order_by('-order').first()

    next_lesson = Lesson.objects.filter(
        course=course,
        order__gt=lesson.order
    ).order_by('order').first()

    lesson_html = markdown.markdown(
        lesson.content,
        extensions=['fenced_code', 'tables']
    )

    is_completed = LessonProgress.objects.filter(
        student=request.user,
        lesson=lesson,
        completed=True
    ).exists()

    return render(request, 'main/lesson_detail.html', {
        'course': course,
        'lesson': lesson,
        'lesson_html': lesson_html,
        'previous_lesson': previous_lesson,
        'next_lesson': next_lesson,
        'is_completed': is_completed,
    })

@login_required
def MarkLessonComplete(request, course_id, lesson_id):

    course = get_object_or_404(Course, id=course_id)

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        course=course
    )

    progress, created = LessonProgress.objects.get_or_create(
        student=request.user,
        lesson=lesson
    )

    if not progress.completed:
        progress.completed = True
        progress.completed_at = timezone.now()
        progress.save()

    return redirect(
        'lesson_detail',
        course_id=course.id,
        lesson_id=lesson.id
    )