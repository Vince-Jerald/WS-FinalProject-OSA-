from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import College, Program, PartnerCompany
from .forms import PartnerCompanyForm


def college_list(request):
	colleges = College.objects.annotate(program_count=Count('program'))
	return render(request, "partnerships/college_list.html", {"colleges": colleges})


def home(request):
	# same data as partner_list but rendering the homepage template
	partners = PartnerCompany.objects.all().select_related('program', 'program__college')
	colleges = College.objects.all()

	# Filtering
	college_id = request.GET.get('college')
	if college_id:
		partners = partners.filter(program__college_id=college_id)

	status = request.GET.get('status')
	if status:
		partners = partners.filter(status=status)

	year = request.GET.get('year')
	if year:
		partners = partners.filter(start_date__year__lte=year, end_date__year__gte=year)

	return render(request, "partnerships/home.html", {
		"partners": partners,
		"colleges": colleges
	})


def program_list(request):
	programs = Program.objects.annotate(partner_count=Count('partners'))
	return render(request, "partnerships/program_list.html", {"programs": programs})


def partner_list(request):
	partners = PartnerCompany.objects.all().select_related('program', 'program__college')
	colleges = College.objects.all()
	
	# Filtering
	college_id = request.GET.get('college')
	if college_id:
		partners = partners.filter(program__college_id=college_id)
	
	status = request.GET.get('status')
	if status:
		partners = partners.filter(status=status)
	
	year = request.GET.get('year')
	if year:
		partners = partners.filter(start_date__year__lte=year, end_date__year__gte=year)
	
	return render(request, "partnerships/partner_list.html", {
		"partners": partners,
		"colleges": colleges
	})


def partner_detail(request, pk):
	partner = get_object_or_404(PartnerCompany, pk=pk)
	return render(request, "partnerships/partner_detail.html", {"partner": partner})


def partner_add(request):
	if request.method == "POST":
		form = PartnerCompanyForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect('partnerships:partner-list')
	else:
		form = PartnerCompanyForm()
	
	return render(request, "partnerships/partner_form.html", {"form": form, "action": "Add"})


def partner_edit(request, pk):
	partner = get_object_or_404(PartnerCompany, pk=pk)
	if request.method == "POST":
		form = PartnerCompanyForm(request.POST, instance=partner)
		if form.is_valid():
			form.save()
			return redirect('partnerships:partner-detail', pk=partner.pk)
	else:
		form = PartnerCompanyForm(instance=partner)
	
	return render(request, "partnerships/partner_form.html", {"form": form, "action": "Edit"})


def partner_delete(request, pk):
	partner = get_object_or_404(PartnerCompany, pk=pk)
	if request.method == "POST":
		partner.delete()
		return redirect('partnerships:partner-list')
	
	return render(request, "partnerships/partner_confirm_delete.html", {"partner": partner})
