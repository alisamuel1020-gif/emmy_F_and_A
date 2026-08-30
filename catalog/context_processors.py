from django.conf import settings


def whatsapp_number(request):
    """Makes the WhatsApp number available in every template."""
    return {'WHATSAPP_NUMBER': getattr(settings, 'WHATSAPP_NUMBER', '')}
