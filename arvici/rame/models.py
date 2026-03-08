from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100, null=False)
    email = models.EmailField(blank=True)
    university = models.CharField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Professor(models.Model):
    name = models.CharField(max_length=100, null=False)
    email = models.EmailField(blank=True)
    department = models.CharField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=100, null=False)

    def __str__(self):
        return self.name
    
class RecommendationRequest(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    message = models.TextField()
    
    status =    models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('accepted', 'Accepted'),
            ('rejected', 'Rejected'),],
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"message: {self.message}"

class RecommendationLetter(models.Model):
    request = models.OneToOneField(RecommendationRequest, on_delete=models.CASCADE)
    content = models.TextField()
    skills = models.ManyToManyField(Skill, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)

    

