from django.db import migrations


POULAIN_LABELS = {
    'fiction': [
        "Poulain d'Or (Fiction)",
        "Poulain d'Argent (Fiction)",
        "Poulain de Bronze (Fiction)",
    ],
    'documentaire': [
        "Poulain d'Or (Documentaire)",
        "Poulain d'Argent (Documentaire)",
        "Poulain de Bronze (Documentaire)",
    ],
}


def update_poulain_names(apps, schema_editor):
    database = schema_editor.connection.alias
    Categorie = apps.get_model('films', 'Categorie')
    PrixFilm = apps.get_model('films', 'PrixFilm')

    for typefilms, noms in POULAIN_LABELS.items():
        categorie = Categorie.objects.using(database).filter(
            typefilms=typefilms,
            metrique='court_metrage',
        ).first()
        if categorie is None:
            continue
        for rang, nom_prix in enumerate(noms, start=1):
            PrixFilm.objects.using(database).filter(
                categorie_id=categorie.pk,
                rang=rang,
            ).update(nom_prix=nom_prix)


def restore_poulain_names(apps, schema_editor):
    database = schema_editor.connection.alias
    Categorie = apps.get_model('films', 'Categorie')
    PrixFilm = apps.get_model('films', 'PrixFilm')
    old_names = [
        "Poulain d'Or",
        "Poulain d'Argent",
        "Poulain de Bronze",
    ]

    for typefilms in POULAIN_LABELS:
        categorie = Categorie.objects.using(database).filter(
            typefilms=typefilms,
            metrique='court_metrage',
        ).first()
        if categorie is None:
            continue
        for rang, nom_prix in enumerate(old_names, start=1):
            PrixFilm.objects.using(database).filter(
                categorie_id=categorie.pk,
                rang=rang,
            ).update(nom_prix=nom_prix)


class Migration(migrations.Migration):

    dependencies = [
        ('films', '0002_categorie_typefilms_metrique'),
    ]

    operations = [
        migrations.RunPython(update_poulain_names, restore_poulain_names),
    ]
