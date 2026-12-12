from django import forms
from .models import Course, Lesson


class CourseForm(forms.ModelForm):

    price = forms.DecimalField(
        required=False,
        min_value=0,
        max_digits=10,
        decimal_places=2
    )

    class Meta:
        model = Course

        fields = [
            'title',
            'description',
            'category',
            'level',
            'pricing_type',
            'price',
            'thumbnail',
            'instructor',
            'duration',
            'duration_unit',
            'status',
        ]

    def clean_price(self):
        price = self.cleaned_data.get('price')
        return price if price is not None else 0
    
class LessonForm(forms.ModelForm):
    
    class Meta:
        model = Lesson
        
        fields = [
            'title',
            'description',
            'content',
            'youtube_url',
            'order',
        ]