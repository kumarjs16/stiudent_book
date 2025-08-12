from django.contrib import admin
from .models import *
# Register your models here.

class SubjectAdmin(admin.ModelAdmin):
    list_display = ['id','name','school_class']
    list_filter = ('name','school_class')


class UnitAdmin(admin.ModelAdmin):
    list_display = ['id','unit_name','subject' ]
    list_filter = ('subject',)


class ChapterAdmin(admin.ModelAdmin):
    list_display = ['id','chapter_name','unit' ]

class TopicAdmin(admin.ModelAdmin):
    list_display = ['id','topic_name','chapter_name' ]



class SubTopicAdmin(admin.ModelAdmin):
    list_display = ['id','subtopic_name','topic_name' ]
    





admin.site.register(Subject,SubjectAdmin)
admin.site.register(Unit,UnitAdmin)
admin.site.register(Chapter,ChapterAdmin)
admin.site.register(Topic,TopicAdmin)
admin.site.register(SubTopic,SubTopicAdmin)

