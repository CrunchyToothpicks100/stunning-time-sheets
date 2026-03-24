from django.db import models


class Project(models.Model):
    name = models.CharField(max_length=255)


class Sheet(models.Model):
    date = models.DateField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    activity = models.CharField(max_length=255)
    start = models.TimeField()
    end = models.TimeField()
