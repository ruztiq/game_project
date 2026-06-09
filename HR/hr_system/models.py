from django.db import models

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
