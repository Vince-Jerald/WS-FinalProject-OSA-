from django.db import models
from django.utils import timezone


class College(models.Model):
	name = models.CharField(max_length=255)

	class Meta:
		ordering = ['name']

	def __str__(self):
		return self.name


class Program(models.Model):
	name = models.CharField(max_length=255)
	college = models.ForeignKey(College, on_delete=models.SET_NULL, null=True, blank=True,
								help_text='Leave blank for general (HCDC) or uncategorized')

	class Meta:
		ordering = ['name']

	def __str__(self):
		return self.name


class PartnerCompany(models.Model):
	STATUS_NOTARIZED = 'notarized'
	STATUS_PROCESSING = 'processing'
	STATUS_EXPIRED = 'expired'

	STATUS_CHOICES = [
		(STATUS_NOTARIZED, 'Notarized'),
		(STATUS_PROCESSING, 'Processing'),
		(STATUS_EXPIRED, 'Expired'),
	]

	program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='partners')
	company_name = models.CharField(max_length=255)
	address = models.CharField(max_length=255, blank=True)
	contact_person = models.CharField(max_length=255, blank=True)
	email = models.EmailField(blank=True)
	start_date = models.DateField()
	end_date = models.DateField()
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PROCESSING)
	notes = models.TextField(blank=True)

	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['-end_date', 'company_name']

	def __str__(self):
		return f"{self.company_name} ({self.program})"

	def is_expired(self):
		return timezone.now().date() > self.end_date

	def save(self, *args, **kwargs):
		# Auto-set status to expired if end_date passed
		if self.end_date and timezone.now().date() > self.end_date:
			self.status = self.STATUS_EXPIRED
		super().save(*args, **kwargs)
