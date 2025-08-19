from django import forms

class SeatSelectionForm(forms.Form):
    seats = forms.MultipleChoiceField(widget=forms.CheckboxSelectMultiple)

    def __init__(self, *args,**kwargs):
        choices = kwargs.pop('choices', [])
        super().__init__(*args, **kwargs)
        self.fields['seats'].choices =choices

        
