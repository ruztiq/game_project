from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Employee
from datetime import date

def create_initial_data():
    if Employee.objects.count() == 0:
        mock_data = [
            ("Hans", "Müller", "1985-05-12", "HR-2026-001", "Softwareentwickler", "IT-Infrastruktur", "2020-01-15", "Unbefristet", 40, "Master of Science", "Python, Django, SQL", True, 5200.00, 1, "987654321M001", 24, 3, False),
            ("Sabine", "Schneider", "1990-08-22", "HR-2026-002", "HR-Managerin", "Personalwesen", "2018-03-01", "Unbefristet", 38, "Bachelor of Arts", "Personalrecht, Recruiting", True, 4500.00, 3, "123456789S002", 28, 0, False),
            ("Thomas", "Fischer", "1978-11-02", "HR-2026-003", "Projektleiter", "Produktmanagement", "2015-06-10", "Unbefristet", 40, "Diplom-Ingenieur", "Scrum, Jira, Budgetierung", True, 6100.00, 4, "564738291F003", 18, 7, False),
            ("Anna", "Weber", "1993-03-14", "HR-2026-004", "UI/UX Designerin", "Marketing", "2022-09-01", "Befristet", 40, "Bachelor of Science", "Figma, Adobe CC, HTML", True, 3900.00, 1, "192837465W004", 30, 2, False),
            ("Michael", "Wagner", "1982-01-30", "HR-2026-005", "Systemadministrator", "IT-Infrastruktur", "2012-11-01", "Unbefristet", 40, "Fachinformatiker", "Linux, Docker, Netzwerke", True, 4800.00, 1, "837465920W005", 22, 5, False),
            ("Julia", "Becker", "1995-07-19", "HR-2026-006", "Content Managerin", "Marketing", "2024-01-01", "Befristet", 20, "Bachelor of Arts", "Copywriting, SEO, Excel", True, 2100.00, 1, "293847561B006", 15, 0, True),
            ("Andreas", "Schulz", "1988-10-05", "HR-2026-007", "Finanzbuchhalter", "Finanzen & Controlling", "2019-05-01", "Unbefristet", 40, "Betriebswirt", "DATEV, Steuerrecht, Excel", True, 5000.00, 5, "485769201S007", 26, 1, False),
            ("Laura", "Hoffmann", "1991-04-25", "HR-2026-008", "Data Analyst", "Produktmanagement", "2021-02-15", "Unbefristet", 40, "Master of Science", "Python, R, Tableau", True, 5400.00, 1, "594837261H008", 25, 4, False),
            ("Stefan", "Koch", "1975-12-12", "HR-2026-009", "Senior Sales Manager", "Vertrieb", "2010-08-01", "Unbefristet", 40, "Kaufmann", "B2B Vertrieb, Verhandlung", True, 6500.00, 3, "102938475K009", 20, 12, False),
            ("Elena", "Bauer", "1994-06-08", "HR-2026-010", "Junior Recruiterin", "Personalwesen", "2025-03-01", "Befristet", 30, "Bachelor of Arts", "Active Sourcing, Deutsch C1", True, 3200.00, 1, "857493021B010", 30, 0, False)
        ]
        for item in mock_data:
            Employee.objects.create(
                first_name=item[0], last_name=item[1], birth_date=item[2], personal_number=item[3],
                position=item[4], department=item[5], hire_date=item[6], contract_type=item[7],
                weekly_hours=item[8], education=item[9], skills=item[10], fuehrungszeugnis=item[11],
                salary=item[12], tax_class=item[13], social_sec_num=item[14], remaining_vacation=item[15],
                sick_days=item[16], parental_leave=item[17]
            )

def dashboard(request):
    create_initial_data()
    if request.method == 'POST':
        Employee.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            birth_date=request.POST.get('birth_date') or None,
            personal_number=request.POST.get('personal_number'),
            position=request.POST.get('position'),
            department=request.POST.get('department'),
            hire_date=request.POST.get('hire_date'),
            contract_type=request.POST.get('contract_type'),
            weekly_hours=int(request.POST.get('weekly_hours') or 40),
            education=request.POST.get('education'),
            skills=request.POST.get('skills'),
            fuehrungszeugnis=request.POST.get('fuehrungszeugnis') == 'on',
            salary=float(request.POST.get('salary') or 0),
            tax_class=int(request.POST.get('tax_class') or 1),
            social_sec_num=request.POST.get('social_sec_num'),
            remaining_vacation=int(request.POST.get('remaining_vacation') or 30),
            sick_days=int(request.POST.get('sick_days') or 0),
            parental_leave=request.POST.get('parental_leave') == 'on'
        )
        return redirect('dashboard')
    employees = Employee.objects.all().order_by('personal_number')
    return render(request, 'hr_system/dashboard.html', {'employees': employees})

def info_page(request):
    return render(request, 'hr_system/info.html')

def generate_contract(request, employee_id):
    employee = get_object_or_404(Employee, pk=employee_id)
    contract_text = f"""DIGITALE PERSONALAKTE - ARBEITSVERTRAG

Zwischen dem Arbeitgeber: SmartHR GmbH, Berlin
und dem Arbeitnehmer: {employee.first_name} {employee.last_name} (Pers.-Nr: {employee.personal_number})

1. BEGINN: Das Arbeitsverhältnis beginnt am {employee.hire_date}.
2. TÄTIGKEIT: Der Arbeitnehmer wird als "{employee.position}" in der Abteilung "{employee.department}" eingestellt.
3. ARBEITSZEIT: Die regelmäßige wöchentliche Arbeitszeit beträgt {employee.weekly_hours} Stunden.
4. VERGÜTUNG: Das monatliche Bruttogehalt beträgt {employee.salary} EUR bei Steuerklasse {employee.tax_class}.
5. URLAUB: Jährlicher Erholungsurlaub von {employee.remaining_vacation} Tagen.

Ort: Berlin, Datum: {date.today()}
"""
    response = HttpResponse(contract_text, content_type='text/plain; charset=utf-8')
    response['Content-Disposition'] = f'attachment; filename="personalakte_{employee.last_name}.txt"'
    return response
