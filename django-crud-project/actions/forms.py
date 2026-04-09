from django import forms
from actions.models import ActionsModel


class ActionsForm(forms.ModelForm):
    class Meta:
        model = ActionsModel
        fields = "__all__"
        widgets = {
            'name' : forms.TextInput(attrs={'class':'form-control col-md-3'}),
            'email' : forms.EmailInput(attrs={'class':'form-control col-md-3'}),
            'password' : forms.PasswordInput(attrs={'class':'form-control col-md-3'}),
        }