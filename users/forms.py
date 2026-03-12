from django import forms
# class AddbookForm(forms.Form):
#     title=forms.CharField()
#     author=forms.CharField()
#     price=forms.IntegerField()
#     pages=forms.IntegerField()
#     language=forms.CharField()
from users.models import Employee
class AddemployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields='__all__'