from django.db import migrations


def create_product_manager_group(apps, schema_editor):
    # On a brand-new database, Django creates model permissions via a
    # post_migrate signal that fires only after every migration in this
    # run has applied — meaning they may not exist yet at this point.
    # Force-create them now so the query below reliably finds them,
    # whether this is a fresh install or an upgrade of an existing site.
    from django.contrib.auth.management import create_permissions

    for app_config in apps.get_app_configs():
        app_config.models_module = True
        create_permissions(app_config, verbosity=0)
        app_config.models_module = None

    Group = apps.get_model('auth', 'Group')
    Permission = apps.get_model('auth', 'Permission')

    group, _ = Group.objects.get_or_create(name='Product Managers')
    perms = Permission.objects.filter(
        content_type__app_label='catalog',
        codename__in=['add_product', 'change_product', 'view_product'],
    )
    group.permissions.set(perms)


def remove_product_manager_group(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.filter(name='Product Managers').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0001_initial'),
        ('auth', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_product_manager_group, remove_product_manager_group),
    ]
