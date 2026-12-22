from datetime import date
from django.core.management.base import BaseCommand
from django.db import transaction
from hr.models import Department, Employee

class Command(BaseCommand):
    help = "Insert missing fictional Week 6 baseline rows; do not overwrite existing rows."
    @transaction.atomic
    def handle(self, *args, **options):
        for pk, name in [(10, "Engineering"), (20, "Human Resources"), (30, "Logistics"), (40, "Finance")]:
            Department.objects.get_or_create(pk=pk, defaults={"department_name": name})
        for code, name, dept, start, active in [
            ("EMP001", "Ada Demo", 10, "2026-01-12", True),
            ("EMP002", "Bola Demo", 20, "2026-02-02", True),
            ("EMP003", "Chidi Demo", 10, "2026-03-09", False),
            ("EMP004", "Dami Demo", 30, "2026-04-06", True),
        ]:
            Employee.objects.get_or_create(pk=code, defaults={"full_name": name, "department_id": dept,
                "start_date": date.fromisoformat(start), "active": active})
        self.stdout.write(self.style.SUCCESS("Baseline rows present; existing values were not overwritten."))
