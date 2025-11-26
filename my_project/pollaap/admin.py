from django.contrib import admin
from .models import projecttype,projectReview ,Store,projectCertificate
# Register your models here.

class projectReviewInline(admin.TabularInline):
    model = projectReview
    extra = 2

class projecttypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'date_added')
    inlines = [projectReviewInline]

class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    filter_horizontal = ('projecttype',)

class projectCertificateAdmin(admin.ModelAdmin):
    list_display = ('project', 'certificate_number')


admin.site.register(projecttype , projecttypeAdmin)
admin.site.register(Store , StoreAdmin)
admin.site.register(projectCertificate , projectCertificateAdmin)


 