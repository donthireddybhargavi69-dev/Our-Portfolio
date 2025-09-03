from django.db import models
from django.utils import timezone

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web', 'Web Development'),
        ('mobile', 'Mobile Development'),
        ('design', 'UI/UX Design'),
        ('branding', 'Branding'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    client = models.CharField(max_length=200)
    completion_date = models.DateField()
    technologies = models.CharField(max_length=500)
    website = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return self.title

class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    bio = models.TextField()
    image = models.ImageField(upload_to='team/', blank=True, null=True)
    education = models.TextField(blank=True, null=True)
    experience = models.TextField(blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    INQUIRY_CHOICES = [
        ('general', 'General Inquiry'),
        ('project', 'Project Proposal'),
        ('collaboration', 'Collaboration'),
        ('job', 'Job Opportunity'),
    ]

    PRICING_PLAN_CHOICES = [
        ('basic', 'Basic - ₹5000'),
        ('professional', 'Professional - ₹8000'),
        ('custom', 'Custom - 9500-11000'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    inquiry_type = models.CharField(max_length=20, choices=INQUIRY_CHOICES, default='general')
    pricing_plan = models.CharField(max_length=20, choices=PRICING_PLAN_CHOICES, blank=True, null=True)
    received_at = models.DateTimeField(default=timezone.now)
    preferred_contact = models.CharField(
        max_length=50,
        choices=[('email1', 'Business Email'), ('email2', 'Personal Email')],
        default='email1'
    )

    def __str__(self):
        return f"{self.name} - {self.subject}"

class Meeting(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    topic = models.CharField(max_length=200)
    notes = models.TextField(default='')
    date = models.DateField()
    time = models.TimeField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Meeting with {self.name} on {self.date} at {self.time}"
