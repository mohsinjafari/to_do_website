from django import forms

class TaskForm(forms.Form):
    title = forms.CharField(max_length=100)
    description = forms.CharField(widget= forms.Textarea())
    is_completed = forms.BooleanField(initial= False, required= False)


class ProfileForm(forms.Form):
    username = forms.CharField(max_length= 150, required= False)
    name = forms.CharField(max_length=100, required= False)
    last_name = forms.CharField(max_length= 100, required= False)
    email = forms.EmailField()
    avatar = forms.ImageField()



