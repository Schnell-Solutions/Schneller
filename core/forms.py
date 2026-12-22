from django import forms
from .models import Inquiry

class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['name', 'email', 'service_interest', 'budget_range', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full bg-transparent border-b border-black/20 py-4 text-xl font-medium focus:outline-none focus:border-sch-red transition placeholder-gray-400',
                'placeholder': 'Your Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full bg-transparent border-b border-black/20 py-4 text-xl font-medium focus:outline-none focus:border-sch-red transition placeholder-gray-400',
                'placeholder': 'Email Address'
            }),
            'service_interest': forms.Select(attrs={
                'class': 'w-full bg-transparent border-b border-black/20 py-4 text-xl font-medium focus:outline-none focus:border-sch-red transition text-gray-600'
            }),
            'budget_range': forms.TextInput(attrs={
                'class': 'w-full bg-transparent border-b border-black/20 py-4 text-xl font-medium focus:outline-none focus:border-sch-red transition placeholder-gray-400',
                'placeholder': 'Estimated Budget (KES/USD)'
            }),
            'message': forms.Textarea(attrs={
                'class': 'w-full bg-transparent border-b border-black/20 py-4 text-xl font-medium focus:outline-none focus:border-sch-red transition placeholder-gray-400 h-32 resize-none',
                'placeholder': 'Tell us about the project...'
            }),
        }