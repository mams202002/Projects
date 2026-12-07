from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, WeightEntry


class UserRegisterForm(UserCreationForm):

    height = forms.DecimalField(
        max_digits=5,
        decimal_places=2,
        required=False,
        label='Height',
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 175.5',
            'class': 'w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 transition duration-150'
        })
    )

    class Meta(UserCreationForm.Meta):
        model = CustomUser

        fields = UserCreationForm.Meta.fields + ('email', 'height')

    def save(self, commit=True):

        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        user.height = self.cleaned_data['height']
        if commit:
            user.save()
        return user

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            field.help_text = ''
            if field_name not in ['password', 'password2']:
                 field.widget.attrs.update({
                    'class': 'w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 transition duration-150'
                })



class WeightEntryForm(forms.ModelForm):

    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='Date of Measurement'
    )

    class Meta:
        model = WeightEntry

        fields = ['date', 'weight']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
      
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 transition duration-150'
            })


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'date_of_birth', 'height', 'current_city', 'nba_team', 'soccer_team','current_basketball_team']

        widgets = {
            'height': forms.NumberInput(attrs={'placeholder': 'Height in cm(e.g., 180.5)'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }


