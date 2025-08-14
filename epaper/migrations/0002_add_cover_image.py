# Generated manually on 2025-08-08

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('epaper', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='epaper',
            name='cover_image',
            field=models.ImageField(blank=True, help_text='Cover image for the e-paper', null=True, upload_to='epaper_covers/%Y/%m/%d/'),
        ),
    ]
