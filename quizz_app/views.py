
from django.shortcuts import render
from django.views.generic.base import TemplateView



class IndexView(TemplateView):
    
    def get_template_names(self):
        return "base.html"