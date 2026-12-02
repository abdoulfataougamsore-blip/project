from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('projections', '0002_spectateurs_et_edition'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='projection',
            name='ancien_tarif',
        ),
    ]
