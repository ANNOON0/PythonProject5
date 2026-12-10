from urllib import request

from django import template
import smartphones.views as views

register = template.Library()

@register.simple_tag()
def get_smartphones():
    return views.phone_id