import os

print("Starte Projekt-Generierung für SmartHR...")

# 1. Структура папок
os.makedirs("hr_system/templates/hr_system", exist_ok=True)
os.makedirs("smarthr_project", exist_ok=True)

# 2. settings.py
with open("smarthr_project/settings.py", "w", encoding="utf-8") as f:
    f.write("""import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-smarthr-key-2026'
DEBUG = True
ALLOWED_HOSTS = []
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'hr_system',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
ROOT_URLCONF = 'smarthr_project.urls'
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]
WSGI_APPLICATION = 'smarthr_project.wsgi.application'
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
LANGUAGE_CODE = 'de-de'
TIME_ZONE = 'Europe/Berlin'
USE_I18N = True
USE_TZ = True
STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
""")

# 3. wsgi.py
with open("smarthr_project/wsgi.py", "w", encoding="utf-8") as f:
    f.write("import os\nfrom django.core.wsgi import get_wsgi_application\nos.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smarthr_project.settings')\napplication = get_wsgi_application()\n")

# 4. main urls.py
with open("smarthr_project/urls.py", "w", encoding="utf-8") as f:
    f.write("""from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hr_system.urls')),
]
""")

# 5. manage.py
with open("manage.py", "w", encoding="utf-8") as f:
    f.write("""#!/usr/bin/env python
import os
import sys
def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smarthr_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Django konnte nicht geladen werden.") from exc
    execute_from_command_line(sys.argv)
if __name__ == '__main__':
    main()
""")

# 6. hr_system/models.py
with open("hr_system/models.py", "w", encoding="utf-8") as f:
    f.write("""from django.db import models

class Employee(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Vorname")
    last_name = models.CharField(max_length=100, verbose_name="Nachname")
    birth_date = models.DateField(verbose_name="Geburtsdatum", null=True, blank=True)
    personal_number = models.CharField(max_length=20, verbose_name="Personalnummer (Pers.-Nr.)", unique=True, null=True)
    position = models.CharField(max_length=100, verbose_name="Position / Stelle")
    department = models.CharField(max_length=100, verbose_name="Abteilung", default="Hauptabteilung")
    hire_date = models.DateField(verbose_name="Einstellungsdatum")
    contract_type = models.CharField(max_length=50, verbose_name="Vertragsart", default='Unbefristet')
    weekly_hours = models.IntegerField(verbose_name="Wochenarbeitszeit (Stunden)", default=40)
    education = models.CharField(max_length=150, verbose_name="Höchster Bildungsabschluss", default="Keine Angabe")
    skills = models.TextField(verbose_name="Fähigkeiten & Qualifikationen")
    fuehrungszeugnis = models.BooleanField(default=True, verbose_name="Polizeiliches Führungszeugnis liegt vor")
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Monatliches Bruttogehalt (EUR)")
    tax_class = models.IntegerField(verbose_name="Lohnsteuerklasse (ELStAM)", default=1)
    social_sec_num = models.CharField(max_length=30, verbose_name="Sozialversicherungsnummer", default="X-XXXXXX-X-XXX")
    remaining_vacation = models.IntegerField(verbose_name="Resturlaub (Tage)", default=30)
    sick_days = models.IntegerField(verbose_name="Krankheitstage (aktuelles Jahr)", default=0)
    parental_leave = models.BooleanField(default=False, verbose_name="In Elternzeit / Mutterschutz")

    def __str__(self):
        return f"{self.personal_number} - {self.last_name}"
""")

# 7. hr_system/views.py
with open("hr_system/views.py", "w", encoding="utf-8") as f:
    f.write("""from django.shortcuts import render, redirect, get_object_or_404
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
    contract_text = f\"\"\"DIGITALE PERSONALAKTE - ARBEITSVERTRAG

Zwischen dem Arbeitgeber: SmartHR GmbH, Berlin
und dem Arbeitnehmer: {employee.first_name} {employee.last_name} (Pers.-Nr: {employee.personal_number})

1. BEGINN: Das Arbeitsverhältnis beginnt am {employee.hire_date}.
2. TÄTIGKEIT: Der Arbeitnehmer wird als "{employee.position}" in der Abteilung "{employee.department}" eingestellt.
3. ARBEITSZEIT: Die regelmäßige wöchentliche Arbeitszeit beträgt {employee.weekly_hours} Stunden.
4. VERGÜTUNG: Das monatliche Bruttogehalt beträgt {employee.salary} EUR bei Steuerklasse {employee.tax_class}.
5. URLAUB: Jährlicher Erholungsurlaub von {employee.remaining_vacation} Tagen.

Ort: Berlin, Datum: {date.today()}
\"\"\"
    response = HttpResponse(contract_text, content_type='text/plain; charset=utf-8')
    response['Content-Disposition'] = f'attachment; filename="personalakte_{employee.last_name}.txt"'
    return response
""")

# 8. hr_system/urls.py
with open("hr_system/urls.py", "w", encoding="utf-8") as f:
    f.write("""from django.urls import path
from . import views
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('rechtliches/', views.info_page, name='info_page'),
    path('contract/<int:employee_id>/', views.generate_contract, name='generate_contract'),
]
""")

# 9. Dashboard HTML Template
with open("hr_system/templates/hr_system/dashboard.html", "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <title>SmartHR - Digitale Personalakte</title>
    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; margin: 0; padding: 0; background-color: #f3f5f7; color: #2c3e50; }
        .header { background-color: #1a252f; color: white; padding: 20px 40px; display: flex; justify-content: space-between; align-items: center; }
        .header h1 { margin: 0; font-size: 22px; }
        .container { padding: 30px 40px; max-width: 1400px; margin: 0 auto; }
        .nav { margin-bottom: 25px; }
        .btn { background-color: #3498db; color: white; padding: 10px 18px; text-decoration: none; border-radius: 4px; font-weight: bold; font-size: 14px; border: none; cursor: pointer; display: inline-block; }
        .btn-success { background-color: #2ecc71; }
        .btn-info { background-color: #9b59b6; }
        .btn:hover { opacity: 0.9; }
        .card { background: white; padding: 25px; border-radius: 6px; box-shadow: 0 2px 5px rgba(0,0,0,0.05); margin-bottom: 30px; border: 1px solid #e2e8f0; }
        .card h2 { margin-top: 0; font-size: 18px; border-bottom: 2px solid #edf2f7; padding-bottom: 10px; color: #1a252f; }
        .form-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 15px; margin-bottom: 15px; }
        .form-group { display: flex; flex-direction: column; }
        .form-group label { font-size: 13px; font-weight: 600; margin-bottom: 5px; }
        .form-group input, .form-group select, .form-group textarea { padding: 8px; border: 1px solid #cbd5e0; border-radius: 4px; font-size: 14px; }
        table { width: 100%; border-collapse: collapse; background: white; border-radius: 6px; overflow: hidden; box-shadow: 0 2px 5px rgba(0,0,0,0.05); border: 1px solid #e2e8f0; }
        th { background-color: #2c3e50; color: white; padding: 14px; text-align: left; font-size: 14px; font-weight: 600; }
        td { padding: 12px 14px; border-bottom: 1px solid #edf2f7; font-size: 14px; }
        .clickable-row { cursor: pointer; background-color: #ffffff; transition: background 0.2s; }
        .clickable-row:hover { background-color: #f7fafc; }
        .details-row { display: none; background-color: #f8fafc; }
        .details-container { padding: 20px; border-left: 4px solid #3498db; display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
        .details-section { background: white; padding: 15px; border-radius: 4px; border: 1px solid #e2e8f0; }
        .details-section h4 { margin-top: 0; margin-bottom: 10px; color: #3498db; border-bottom: 1px solid #edf2f7; padding-bottom: 5px; font-size: 14px; }
        .details-section p { margin: 5px 0; font-size: 13px; }
        .badge { background: #e2e8f0; padding: 2px 6px; border-radius: 4px; font-size: 11px; font-weight: bold; }
        .badge-success { background: #d4edda; color: #155724; }
    </style>
    <script>
        function toggleDetails(id) {
            var row = document.getElementById('details-' + id);
            row.style.display = (row.style.display === 'table-row') ? 'none' : 'table-row';
        }
    </script>
</head>
<body>
    <div class="header">
        <h1>SmartHR - Management digitaler Personalakten</h1>
        <span style="font-size: 13px; color: #bdc3c7;">DSGVO-konform</span>
    </div>
    <div class="container">
        <div class="nav">
            <a href="{% url 'dashboard' %}" class="btn">Mitarbeiter-Datenbank</a>
            <a href="{% url 'info_page' %}" class="btn btn-info" style="margin-left: 10px;">Rechtliche Vorgaben</a>
        </div>
        <div class="card">
            <h2>Neue Personalakte anlegen (Personalstammbogen)</h2>
            <form method="POST">
                {% csrf_token %}
                <div class="form-grid">
                    <div class="form-group"><label>Personalnummer:</label><input type="text" name="personal_number" placeholder="z.B. HR-2026-011" required></div>
                    <div class="form-group"><label>Vorname:</label><input type="text" name="first_name" required></div>
                    <div class="form-group"><label>Nachname:</label><input type="text" name="last_name" required></div>
                    <div class="form-group"><label>Geburtsdatum:</label><input type="date" name="birth_date" required></div>
                </div>
                <div class="form-grid">
                    <div class="form-group"><label>Position / Stelle:</label><input type="text" name="position" required></div>
                    <div class="form-group"><label>Abteilung:</label><input type="text" name="department" required></div>
                    <div class="form-group"><label>Einstellungsdatum:</label><input type="date" name="hire_date" required></div>
                    <div class="form-group"><label>Vertragsart:</label><select name="contract_type"><option value="Unbefristet">Unbefristet</option><option value="Befristet">Befristet</option></select></div>
                </div>
                <div class="form-grid">
                    <div class="form-group"><label>Wochenstunden:</label><input type="number" name="weekly_hours" value="40" required></div>
                    <div class="form-group"><label>Monatsgehalt (Brutto):</label><input type="number" step="0.01" name="salary" required></div>
                    <div class="form-group"><label>Lohnsteuerklasse:</label><input type="number" name="tax_class" value="1" required></div>
                    <div class="form-group"><label>Sozialversicherungs-Nr:</label><input type="text" name="social_sec_num" required></div>
                </div>
                <div class="form-grid">
                    <div class="form-group"><label>Bildungsabschluss:</label><input type="text" name="education" required></div>
                    <div class="form-group"><label>Fähigkeiten:</label><input type="text" name="skills" required></div>
                    <div class="form-group"><label>Resturlaub (Tage):</label><input type="number" name="remaining_vacation" value="30" required></div>
                    <div class="form-group"><label>Krankheitstage:</label><input type="number" name="sick_days" value="0" required></div>
                </div>
                <div style="margin-top: 15px; display: flex; gap: 30px;">
                    <label><input type="checkbox" name="fuehrungszeugnis" checked> Führungszeugnis liegt vor</label>
                    <label><input type="checkbox" name="parental_leave"> In Elternzeit</label>
                </div>
                <button type="submit" class="btn btn-success" style="margin-top: 20px;">Personalakte speichern</button>
            </form>
        </div>
        <h2>Digitale Personalaktenliste (Zeile anklicken für Details)</h2>
        <table>
            <thead>
                <tr><th>Pers.-Nr.</th><th>Name</th><th>Position</th><th>Abteilung</th><th>Einstellungsdatum</th><th>Vertragsart</th><th>Aktion</th></tr>
            </thead>
            <tbody>
                {% for emp in employees %}
                <tr class="clickable-row" onclick="toggleDetails('{{ emp.id }}')">
                    <td style="font-weight: bold; color: #3498db;">{{ emp.personal_number }}</td>
                    <td><strong>{{ emp.last_name }}</strong>, {{ emp.first_name }}</td>
                    <td>{{ emp.position }}</td>
                    <td>{{ emp.department }}</td>
                    <td>{{ emp.hire_date|date:"d.m.Y" }}</td>
                    <td>{{ emp.contract_type }}</td>
                    <td><a href="{% url 'generate_contract' emp.id %}" class="btn" style="padding: 5px 10px; font-size: 12px;" onclick="event.stopPropagation();">Exportieren</a></td>
                </tr>
                <tr id="details-{{ emp.id }}" class="details-row">
                    <td colspan="7">
                        <div class="details-container">
                            <div class="details-section">
                                <h4>1. Persönliche Daten & SV</h4>
                                <p><strong>Geburtsdatum:</strong> {{ emp.birth_date|date:"d.m.Y" }}</p>
                                <p><strong>SV-Nummer:</strong> {{ emp.social_sec_num }}</p>
                                <p><strong>Führungszeugnis:</strong> {% if emp.fuehrungszeugnis %}<span class="badge badge-success">Vorhanden</span>{% else %}<span class="badge">Fehlt</span>{% endif %}</p>
                            </div>
                            <div class="details-section">
                                <h4>2. Vergütung & Qualifikation</h4>
                                <p><strong>Bruttogehalt:</strong> {{ emp.salary }} EUR</p>
                                <p><strong>Steuerklasse:</strong> {{ emp.tax_class }}</p>
                                <p><strong>Abschluss:</strong> {{ emp.education }}</p>
                                <p><strong>Fähigkeiten:</strong> {{ emp.skills }}</p>
                            </div>
                            <div class="details-section">
                                <h4>3. Abwesenheiten</h4>
                                <p><strong>Arbeitszeit:</strong> {{ emp.weekly_hours }} Std/Woche</p>
                                <p><strong>Resturlaub:</strong> {{ emp.remaining_vacation }} Tage</p>
                                <p><strong>Krankheitstage:</strong> {{ emp.sick_days }}</p>
                                <p><strong>Status:</strong> {% if emp.parental_leave %}Elternzeit{% else %}Aktiv{% endif %}</p>
                            </div>
                        </div>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</body>
</html>
""")

# 10. Info HTML Template
with open("hr_system/templates/hr_system/info.html", "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <title>SmartHR - Rechtliche Richtlinien</title>
    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; margin: 0; padding: 0; background-color: #f3f5f7; color: #2c3e50; line-height: 1.6; }
        .header { background-color: #1a252f; color: white; padding: 20px 40px; }
        .header h1 { margin: 0; font-size: 22px; }
        .container { padding: 30px 40px; max-width: 900px; margin: 0 auto; }
        .btn { background-color: #34495e; color: white; padding: 10px 18px; text-decoration: none; border-radius: 4px; font-weight: bold; font-size: 14px; display: inline-block; margin-bottom: 20px; }
        .card { background: white; padding: 30px; border-radius: 6px; box-shadow: 0 2px 5px rgba(0,0,0,0.05); border: 1px solid #e2e8f0; }
        h2 { color: #2c3e50; font-size: 20px; border-bottom: 2px solid #3498db; padding-bottom: 8px; }
    </style>
</head>
<body>
    <div class="header"><h1>SmartHR - Rechtlicher Rahmen (Haufe Richtlinien)</h1></div>
    <div class="container">
        <a href="{% url 'dashboard' %}" class="btn">← Zurück zur Datenbank</a>
        <div class="card">
            <h2>Führung von digitalen Personalakten</h2>
            <p>Die erfassten Daten unterliegen der höchsten Vertraulichkeit nach DSGVO. Die Struktur dieses Systems wurde an das Bundesbeamtengesetz und Urteile des Bundesarbeitsgerichts (BAG) angepasst.</p>
            <h2>Mindestdokumentation</h2>
            <p>Das System bildet Pflichtaufzeichnungen nach dem Steuer-, Nachweis- und Sozialversicherungsrecht ab, inklusive Lohnsteuerdaten, Abwesenheiten (Krankheit/Urlaub) und Qualifikationsnachweisen.</p>
        </div>
    </div>
</body>
</html>
""")

print("Projekt erfolgreich generiert!")
print("Führen Sie nun aus:")
print("1. pip install django")
print("2. python manage.py makemigrations")
print("3. python manage.py migrate")
print("4. python manage.py runserver")