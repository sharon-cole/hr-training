from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Department", fields=[
            ("department_id", models.PositiveIntegerField(primary_key=True, serialize=False)),
            ("department_name", models.CharField(max_length=100, unique=True))]),
        migrations.CreateModel(name="Employee", fields=[
            ("employee_code", models.CharField(max_length=20, primary_key=True, serialize=False)),
            ("full_name", models.CharField(max_length=100)), ("start_date", models.DateField()),
            ("active", models.BooleanField(default=True)),
            ("department", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="employees", to="hr.department"))])]
