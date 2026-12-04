from django import forms

class RegistrationForm(forms.Form):
    MAJOR_CHOICES = [
        ("", "Select a major"),
        ("CS", "Computer Science"),
        ("IT", "Information Technology"),
        ("SE", "Software Engineering"),
        ("MATH", "Mathematics"),
        ("PHYS", "Physics"),
        ("OTHER", "Other"),
    ]
    
    CLASS_STANDING_CHOICES = [
        ("freshman", "Freshman"),
        ("sophomore", "Sophomore"),
        ("junior", "Junior"),
        ("senior", "Senior"),
        ("graduate", "Graduate"),
    ]
    
    LANGUAGE_CHOICES = [
        ("python", "Python"),
        ("java", "Java"),
        ("c++", "C++"),
        ("javascript", "JavaScript"),
        ("other", "Other"),
    ]       
    
    student_name = forms.CharField(
        label="Student Name",
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    
    student_id = forms.CharField(
        label="Student ID",
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )       
    
    student_major = forms.ChoiceField(
        label="Student Major",
        choices=MAJOR_CHOICES,
        required=True,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    
    class_standing = forms.ChoiceField(
        label="Class Standing",
        choices=CLASS_STANDING_CHOICES,
        required=True,
        widget=forms.RadioSelect,
    )
    
    programming_languages = forms.MultipleChoiceField(
        label="Programming Languages Known",
        choices=LANGUAGE_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )   
    
    expected_graduation_year = forms.IntegerField(
        label="Expected Graduation Year",
        min_value=2026,
        max_value=2050,
        widget=forms.NumberInput(attrs={'min': 2026, 'max': 2050, 'class': 'form-control'}),    
    )
    
    comments = forms.CharField(
        label="Comments",
        widget=forms.Textarea(attrs={'rows': 4}),
    )