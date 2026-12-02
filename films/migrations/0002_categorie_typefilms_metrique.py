import django.db.models.deletion
from django.db import migrations, models


def create_categories_and_assign_films(apps, schema_editor):
    database = schema_editor.connection.alias
    Categorie = apps.get_model('films', 'Categorie')
    Film = apps.get_model('films', 'Film')
    PrixFilm = apps.get_model('films', 'PrixFilm')

    categories = [
        (
            'fiction',
            'long_metrage',
            [
                "Étalon d'Or de Yennenga (Fiction)",
                "Étalon d'Argent de Yennenga (Fiction)",
                "Étalon de Bronze de Yennenga (Fiction)",
            ],
        ),
        (
            'documentaire',
            'long_metrage',
            [
                "Étalon d'Or de Yennenga (Documentaire)",
                "Étalon d'Argent de Yennenga (Documentaire)",
                "Étalon de Bronze de Yennenga (Documentaire)",
            ],
        ),
        (
            'fiction',
            'court_metrage',
            [
                "Poulain d'Or (Fiction)",
                "Poulain d'Argent (Fiction)",
                "Poulain de Bronze (Fiction)",
            ],
        ),
        (
            'documentaire',
            'court_metrage',
            [
                "Poulain d'Or (Documentaire)",
                "Poulain d'Argent (Documentaire)",
                "Poulain de Bronze (Documentaire)",
            ],
        ),
    ]
    for typefilms, metrique, prix_noms in categories:
        categorie, _ = Categorie.objects.using(database).get_or_create(
            typefilms=typefilms,
            metrique=metrique,
        )
        Film.objects.using(database).filter(
            typefilms=typefilms,
            metrique=metrique,
        ).update(categorie_id=categorie.pk)
        for rang, nom_prix in enumerate(prix_noms, start=1):
            PrixFilm.objects.using(database).get_or_create(
                categorie_id=categorie.pk,
                rang=rang,
                defaults={
                    'nom_prix': nom_prix,
                    'description': '',
                },
            )


def restore_film_classification(apps, schema_editor):
    database = schema_editor.connection.alias
    Film = apps.get_model('films', 'Film')

    for film in Film.objects.using(database).select_related('categorie').exclude(categorie__isnull=True):
        Film.objects.using(database).filter(pk=film.pk).update(
            typefilms=film.categorie.typefilms,
            metrique=film.categorie.metrique,
        )


class Migration(migrations.Migration):

    dependencies = [
        ('films', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='film',
            old_name='categorie',
            new_name='typefilms',
        ),
        migrations.CreateModel(
            name='Categorie',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('typefilms', models.CharField(choices=[('documentaire', 'Documentaire'), ('fiction', 'Fiction')], max_length=50)),
                ('metrique', models.CharField(choices=[('court_metrage', 'Court métrage'), ('long_metrage', 'Long métrage')], max_length=50)),
            ],
            options={
                'verbose_name': 'Catégorie de film',
                'verbose_name_plural': 'Catégories de films',
                'ordering': ['typefilms', 'metrique'],
            },
        ),
        migrations.AddConstraint(
            model_name='categorie',
            constraint=models.UniqueConstraint(fields=('typefilms', 'metrique'), name='unique_categorie_typefilms_metrique'),
        ),
        migrations.AddField(
            model_name='film',
            name='categorie',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.PROTECT, related_name='films', to='films.categorie'),
        ),
        migrations.AddField(
            model_name='prixfilm',
            name='categorie',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.PROTECT, related_name='prix', to='films.categorie'),
        ),
        migrations.AddField(
            model_name='prixfilm',
            name='rang',
            field=models.PositiveSmallIntegerField(choices=[(1, '1er'), (2, '2eme'), (3, '3eme')], null=True),
        ),
        migrations.RunPython(
            create_categories_and_assign_films,
            restore_film_classification,
        ),
        migrations.RemoveField(
            model_name='film',
            name='typefilms',
        ),
        migrations.RemoveField(
            model_name='film',
            name='metrique',
        ),
        migrations.AlterField(
            model_name='prixfilm',
            name='nom_prix',
            field=models.TextField(editable=False, max_length=150),
        ),
        migrations.AddConstraint(
            model_name='prixfilm',
            constraint=models.UniqueConstraint(fields=('categorie', 'rang'), name='unique_prixfilm_categorie_rang'),
        ),
    ]
