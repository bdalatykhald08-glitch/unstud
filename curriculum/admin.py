from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Tasks)

class LecturesInline(admin.TabularInline):
    model = Lectures
    extra = 1
    fields = ("title_lecture", "number_lecture",
              "file", "record", "video_url")

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name_subject", "number_semester")
    inlines = [LecturesInline]


