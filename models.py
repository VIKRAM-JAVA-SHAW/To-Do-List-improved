from django.db import models

class work(models.Model):
    todo=models.CharField(max_length=500)
    q=models.AutoField(primary_key=True)

    def __str__(self):
        return self.todo
    
class done(models.Model):
    work=models.CharField(max_length=500)
    k=models.IntegerField()

    def __str__(self):
        return self.work

# Create your models here.
