from django.contrib.admin import AdminSite

class TechKartAdminSite(AdminSite):
    site_header = 'TechKart Administration'
    site_title  = 'TechKart Admin'
    index_title = 'Dashboard'

techkart_admin = TechKartAdminSite(name='techkart_admin')