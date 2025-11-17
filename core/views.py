from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import ContactForm, MeetingForm
from django.urls import reverse
from .models import Project, TeamMember, Meeting
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
import json
import logging

from .models import Testimonial

@login_required(login_url='/accounts/login/')
def home(request):
    # Get the 4 most recent projects
    projects = get_portfolio_projects()[:4]  # Only get the first 4 projects
    testimonials = Testimonial.objects.all()
    return render(request, 'core/home.html', {'section': 'home', 'featured_projects': projects, 'testimonials': testimonials})

def get_portfolio_projects():
    """Returns list of portfolio projects - used by both home and portfolio views"""
    projects = Project.objects.all().order_by('-completion_date')
    project_list = []
    for project in projects:
        project_list.append({
            'title': project.title,
            'description': project.description,
            'image': project.image if project.external_image else project.image.url if project.image else '',
            'fallback_image': project.fallback_image if project.fallback_image else 'https://via.placeholder.com/800x500/7f8c8d/ffffff?text=Project+Placeholder',
            'external_image': project.external_image,
            'category': project.category,
            'client': project.client,
            'completion_date': project.completion_date,
            'technologies': project.technologies,
            'website': project.website
        })
    return project_list

@login_required(login_url='/accounts/login/')
def about(request):
    db_team_members = TeamMember.objects.all()
    team_members = []
    for member in db_team_members:
        team_members.append({
            'name': member.name,
            'role': member.role,
            'bio': member.bio,
            'image': member.image.url if member.image else 'images/profile.jpg',
            'education': member.education.split('\n') if member.education else [],
            'experience': member.experience.split('\n') if member.experience else [],
            'skills': [skill.strip() for skill in member.skills.split(',')] if member.skills else []
        })
    return render(request, 'core/about.html', {'section': 'about', 'team_members': team_members})

@login_required(login_url='/accounts/login/')
def services(request):
    return render(request, 'core/services.html', {'section': 'services'})

def get_fallback_image(project_title):
    """Returns appropriate placeholder image path based on project title keywords"""
    # For testing purposes, we'll use online images instead of local SVGs
    title = project_title.lower()
    
    if 'e-commerce' in title or 'ecommerce' in title:
        return 'https://via.placeholder.com/800x500/3498db/ffffff?text=E-Commerce+Platform'
    elif 'mobile' in title or 'app' in title or 'fit' in title:
        return 'https://via.placeholder.com/800x500/e74c3c/ffffff?text=Mobile+App+UI'
    elif 'brand' in title or 'techn' in title:
        return 'https://via.placeholder.com/800x500/9b59b6/ffffff?text=Brand+Identity'
    elif 'crm' in title or 'client' in title:
        return 'https://via.placeholder.com/800x500/34495e/ffffff?text=CRM+System'
    elif 'travel' in title or 'eco' in title:
        return 'https://via.placeholder.com/800x500/2ecc71/ffffff?text=Travel+Platform'
    elif 'finance' in title or 'fin' in title:
        return 'https://via.placeholder.com/800x500/f1c40f/ffffff?text=Finance+App'
    elif 'cafe' in title or 'artisan' in title:
        return 'https://via.placeholder.com/800x500/e67e22/ffffff?text=Cafe+Branding'
    elif 'health' in title or 'medi' in title:
        return 'https://via.placeholder.com/800x500/1abc9c/ffffff?text=Healthcare+Portal'
    elif 'blog' in title:
        return 'https://via.placeholder.com/800x500/95a5a6/ffffff?text=News+Blog'
    elif 'corporate' in title or 'edu' in title or 'learn' in title:
        return 'https://via.placeholder.com/800x500/3498db/ffffff?text=Learning+Platform'
    else:
        return 'https://via.placeholder.com/800x500/7f8c8d/ffffff?text=Project+Placeholder'

@login_required(login_url='/accounts/login/')
def portfolio(request):
    projects = get_portfolio_projects()
    return render(request, 'core/portfolio.html', {'section': 'portfolio', 'projects': projects})

@login_required(login_url='/accounts/login/')
def contact(request):
    selected_member = None
    member_slug = request.GET.get('member')
    
    # Try to fetch the selected member if slug is provided
    if member_slug:
        try:
            selected_member = TeamMember.objects.get(slug=member_slug)
        except TeamMember.DoesNotExist:
            selected_member = None
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            
            # Get team member's email if specified, otherwise use Akash's email
            recipient_email = 'akashcse018@gmail.com'  # Default to Akash's email
            
            # If a team member is specified, route to their email
            if contact_message.team_member:
                try:
                    team_member_obj = TeamMember.objects.get(name=contact_message.team_member)
                    if team_member_obj.email:
                        recipient_email = team_member_obj.email
                except TeamMember.DoesNotExist:
                    pass
            
            # Send email notification
            send_mail(
                f'New Contact Form Submission: {contact_message.subject}',
                f'Name: {contact_message.name}\n'
                f'Email: {contact_message.email}\n'
                f'Team Member: {contact_message.team_member or "Not specified"}\n'
                f'Department: {contact_message.get_department_display() or "Not specified"}\n'
                f'Inquiry Type: {contact_message.get_inquiry_type_display()}\n'
                f'Message: {contact_message.message}',
                settings.DEFAULT_FROM_EMAIL,
                [recipient_email],
                fail_silently=False,
            )
            
            messages.success(request, 'Your message has been sent successfully!')
            return redirect(reverse('contact'))
    else:
        initial_data = {}
        
        # If a team member is selected, pre-fill the subject and team_member fields
        if selected_member:
            initial_data['team_member'] = selected_member.name
            initial_data['subject'] = f'Message for {selected_member.name}'
        
        form = ContactForm(initial=initial_data)
    
    return render(request, 'core/contact.html', {
        'section': 'contact',
        'form': form,
        'selected_member': selected_member
    })

@csrf_exempt
@require_POST
def schedule_meeting(request):
    """AJAX view to handle meeting scheduling"""
    logger = logging.getLogger(__name__)
    try:
        data = json.loads(request.body)



        form = MeetingForm(data)

        # Debug logging
        logger.info(f"Received data: {data}")
        if not form.is_valid():
            logger.error(f"Form errors: {form.errors}")
            logger.error(f"Non-field errors: {form.non_field_errors()}")

        if form.is_valid():
            meeting = form.save()

            # Send confirmation email
            email_body = f"""
            Meeting Scheduled Successfully!

            Details:
            Name: {meeting.name}
            Email: {meeting.email}
            Topic: {meeting.topic}
            Date: {meeting.date}
            Time: {meeting.time}
            """

            if meeting.notes:
                email_body += f"Notes: {meeting.notes}\n"

            email_body += "\nWe'll send you a calendar invite shortly."

            try:
                send_mail(
                    f'Meeting Scheduled: {meeting.topic}',
                    email_body,
                    settings.DEFAULT_FROM_EMAIL,
                    [meeting.email],
                    fail_silently=False,
                )
            except Exception as email_error:
                # Log email error but don't fail the meeting scheduling
                logger.warning(f"Failed to send confirmation email: {str(email_error)}")

            return JsonResponse({
                'success': True,
                'message': 'Meeting scheduled successfully! Check your email for confirmation.',
                'meeting_id': meeting.id,
                'redirect_url': reverse('meetings')
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors
            })

    except json.JSONDecodeError as e:
        return JsonResponse({
            'success': False,
            'message': 'Invalid JSON data received.'
        })
    except Exception as e:
        # Log the actual error for debugging
        logger.error(f"Error scheduling meeting: {str(e)}", exc_info=True)
        return JsonResponse({
            'success': False,
            'message': 'An error occurred while scheduling the meeting. Please try again.'
        })

@staff_member_required
def meetings(request):
    """Admin view to display all scheduled meetings"""
    meetings_list = Meeting.objects.all().order_by('-created_at')
    return render(request, 'core/meetings.html', {'meetings': meetings_list})
