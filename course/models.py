from django.db import models
from user.models import Class
# Create your models here.

class Subject(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='subject_icons/', blank=True, null=True)
    school_class = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='subjects')

    def __str__(self):
        return self.name
    

class Unit(models.Model):
    unit_name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="units")

    def __str__(self):
        return self.unit_name
    
class Chapter(models.Model):
    chapter_name = models.CharField(max_length=255)
    chapter_icon = models.ImageField(upload_to='chapter_icons/', blank=True, null=True)
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name='chapters')

    def __str__(self):
        return self.chapter_name

class Topic(models.Model):
    topic_name = models.CharField(max_length=255)
    chapter_name = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name='topics')
    description = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.topic_name   


class SubTopic(models.Model):
    subtopic_name = models.CharField(max_length=255)
    topic_name = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='subtopics')
    description = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.subtopic_name     
    
