from django.contrib import admin
from .models import College, Program, PartnerCompany


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
	list_display = ('name', )
	search_fields = ('name',)


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
	list_display = ('name', 'college')
	list_filter = ('college',)
	search_fields = ('name',)


@admin.register(PartnerCompany)
class PartnerCompanyAdmin(admin.ModelAdmin):
	list_display = ('company_name', 'program', 'start_date', 'end_date', 'status')
	list_filter = ('status', 'program__college')
	search_fields = ('company_name', 'program__name')
