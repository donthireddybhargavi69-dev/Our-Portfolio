from django.contrib import admin
from .models import ContactMessage, Project, TeamMember, Meeting, Testimonial

# Customize the admin site
admin.site.site_header = "Serendipity Admin"
admin.site.site_title = "Serendipity Admin Portal"
admin.site.index_title = "Welcome to Serendipity Admin"

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'inquiry_type', 'preferred_contact', 'received_at')
    list_filter = ('inquiry_type', 'preferred_contact', 'received_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('received_at',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'client', 'completion_date')
    list_filter = ('category', 'completion_date')
    search_fields = ('title', 'description', 'client', 'technologies')

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'role', 'location')
    search_fields = ('name', 'email', 'role', 'bio', 'skills')
    readonly_fields = ('slug',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'role', 'bio', 'image')
        }),
        ('Contact Details', {
            'fields': ('email', 'phone', 'location'),
            'description': 'These details will appear on the Contact page when users select this team member.'
        }),
        ('Professional Information', {
            'fields': ('education', 'experience', 'skills'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'topic', 'date', 'time', 'created_at')
    list_filter = ('date', 'created_at')
    search_fields = ('name', 'email', 'topic', 'notes')
    readonly_fields = ('created_at',)

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'workplace', 'feedback')
    search_fields = ('name', 'workplace', 'feedback')
