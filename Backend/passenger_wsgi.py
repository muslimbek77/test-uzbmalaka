"""
WSGI config for production deployment on Ahost.
"""
import os
import sys

# Add the project directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Apply WSGI middleware
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
