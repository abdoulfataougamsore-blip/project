import django.db.models.deletion
from django.db import migrations, models


def assign_existing_projections_to_editions(apps, schema_editor):
    database = schema_editor.connection.alias
    Edition = apps.get_model('films', 'Edition')
    Projection = apps.get_model('projections', 'Projection')

    for edition in Edition.objects.using(database).order_by('date_debut', 'pk'):
        Projection.objects.using(database).filter(
            edition__isnull=True,
            date_debut__date__range=(edition.date_debut, edition.date_fin),
        ).update(edition_id=edition.pk)


class Migration(migrations.Migration):

    dependencies = [
        ('films', '0001_initial'),
        ('projections', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='projection',
            old_name='tarif',
            new_name='ancien_tarif',
        ),
        migrations.AlterField(
            model_name='projection',
            name='ancien_tarif',
            field=models.PositiveIntegerField(
                blank=True,
                editable=False,
                null=True,
            ),
        ),
        migrations.AddField(
            model_name='projection',
            name='edition',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.PROTECT,
                related_name='projections',
                to='films.edition',
            ),
        ),
        migrations.AddField(
            model_name='projection',
            name='nombre_de_spectateurs',
            field=models.PositiveIntegerField(null=True),
        ),
        migrations.RunPython(
            assign_existing_projections_to_editions,
            migrations.RunPython.noop,
        ),
    ]
