from django.db import migrations

from web.seed_data import apply_seed_data


def seed_initial(apps, schema_editor):
    apply_seed_data(apps, only_if_empty=True)


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('web', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_initial, reverse_code=noop_reverse),
    ]
