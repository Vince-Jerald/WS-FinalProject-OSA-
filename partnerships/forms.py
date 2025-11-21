from django import forms
from .models import PartnerCompany


class PartnerCompanyForm(forms.ModelForm):
	class Meta:
		model = PartnerCompany
		fields = ['program', 'company_name', 'start_date', 'end_date', 'status', 'notes']
		widgets = {
			'start_date': forms.DateInput(attrs={'type': 'date'}),
			'end_date': forms.DateInput(attrs={'type': 'date'}),
			'notes': forms.Textarea(attrs={'rows': 3}),
		}
