from urllib import request

from django import template
import smartphones.views as views

register = template.Library()

@register.simple_tag()
def get_smartphones():
    return views.phone_id

@register.inclusion_tag()
def show_smartphones('list_categories.html'):
     smartphone = views.phone_id
    return {'smartphones': smartphone}