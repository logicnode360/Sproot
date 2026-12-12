
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView

from .forms import CourseForm, LessonForm
from .models import Course, Lesson


class AdminLogin(LoginView):
    template_name = 'management/admin_login.html'
    redirect_authenticated_user = False
    next_page = reverse_lazy('management:dashboard')

    def form_valid(self, form):
        user = form.get_user()

        if not user.is_superuser:
            form.add_error(None, 'Access denied. Superuser account required.')
            return self.form_invalid(form)

        return super().form_valid(form)


def AdminDashboard(request):
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('management:admin_login')

    courses = Course.objects.all().order_by('-created_at')

    return render(request, 'management/main.html', {
        'courses': courses,
        'total_courses': courses.count(),
        'published_courses': courses.filter(status='published').count(),
        'draft_courses': courses.filter(status='draft').count(),
    })

def AddCourse(request):
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('management:admin_login')

    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)

        if form.is_valid():
            course = form.save(commit=False)
            outcomes = request.POST.getlist('outcomes')
            course.outcomes = '\n'.join(
                outcome for outcome in outcomes if outcome.strip()
            )
            course.save()
            return redirect('management:dashboard')
    else:
        form = CourseForm()

    return render(request, 'management/add_course.html', {
        'form': form
    })

def AddLesson(request, course_id):
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('management:admin_login')
    
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        form = LessonForm(request.POST)
        
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()

            return redirect('management:dashboard')
        
    else:
        form = LessonForm()
            
        context = {
            'form': form,
            'course': course
        }
            
        return render(request, 'management/add_lesson.html', context)
    
def EditCourse(request, course_id):
    if not request.user.is_authenticated or not request.user.is_superuser:
            return redirect('management:admin_login')
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        form = CourseForm(
            request.POST,
            request.FILES,
            instance=course
            )
            
        if form.is_valid():
            form.save()
            
    else:
        form = CourseForm(instance=course)
            
        
    context = {
        'course': course,
        'form': form
    }
    return render(request, 'management/edit_course.html', context)
    
        
def DeleteCourse(request, course_id):
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('management:admin_login')

    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        course.delete()
        return redirect('management:dashboard')

    return render(request, 'management/delete_course.html', {
        'course': course,
    })