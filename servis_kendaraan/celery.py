import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'servis_kendaraan.settings')

app = Celery('servis_kendaraan')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
