import os
import sys

path = '/home/simplicity/emmcatalog'  # Your project folder name
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'emmacatalog.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()