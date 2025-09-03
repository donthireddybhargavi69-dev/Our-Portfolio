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
import json
import logging

def home(request):
    # Get the 4 most recent projects
    projects = get_portfolio_projects()[:4]  # Only get the first 4 projects
    return render(request, 'core/home.html', {'section': 'home', 'featured_projects': projects})

def get_portfolio_projects():
    """Returns list of portfolio projects - used by both home and portfolio views"""
    projects = [
        {
            'title': 'Elegance E-commerce Platform',
            'description': 'A sophisticated e-commerce solution for a high-end fashion retailer. This project features a responsive design, secure payment processing, inventory management, and a customer loyalty program.',
            'image': 'https://images.pexels.com/photos/6214478/pexels-photo-6214478.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/3498db/ffffff?text=E-Commerce+Platform',
            'external_image': True,
            'category': 'Web Development',
            'client': 'Fashion Forward Inc.',
            'completion_date': 'March 2025',
            'technologies': ['Django', 'React', 'PostgreSQL', 'Stripe API', 'AWS'],
            'website': 'https://fashionforward.example.com'
        },
        {
            'title': 'FitTrack Mobile App UI',
            'description': 'A comprehensive UI/UX redesign for a fitness tracking application, focusing on intuitive navigation and data visualization. The design includes custom workout planning interfaces, progress tracking dashboards, and social sharing capabilities.',
            'image': 'https://images.pexels.com/photos/4482900/pexels-photo-4482900.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/e74c3c/ffffff?text=Mobile+App+UI',
            'external_image': True,
            'category': 'UI/UX Design',
            'client': 'FitTrack Technologies',
            'completion_date': 'January 2025',
            'technologies': ['Figma', 'Adobe XD', 'Sketch', 'Principle', 'InVision'],
            'website': 'https://fittrack.example.com'
        },
        {
            'title': 'TechNova Corporate Rebrand',
            'description': 'A complete brand identity overhaul for a technology consulting firm. The project included a new logo design, brand guidelines, marketing materials, and website redesign.',
            'image': 'https://images.pexels.com/photos/6224/hands-people-woman-working.jpg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/9b59b6/ffffff?text=Brand+Identity',
            'external_image': True,
            'category': 'Branding',
            'client': 'TechNova Solutions',
            'completion_date': 'November 2024',
            'technologies': ['Adobe Illustrator', 'Adobe Photoshop', 'InDesign', 'After Effects'],
            'website': 'https://technova.example.com'
        },
        {
            'title': 'ClientSync CRM System',
            'description': 'A custom-built customer relationship management system for a sales team of 50+ representatives. Features include lead tracking, automated follow-ups, performance analytics, and integration with existing enterprise software.',
            'image': 'https://images.pexels.com/photos/7654586/pexels-photo-7654586.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/34495e/ffffff?text=CRM+System',
            'external_image': True,
            'category': 'Web Development',
            'client': 'Global Sales Solutions',
            'completion_date': 'February 2025',
            'technologies': ['Python', 'Django', 'React', 'Redis', 'Docker', 'Kubernetes'],
            'website': 'https://gss-crm.example.com'
        },
        {
            'title': 'EcoTravel Booking Portal',
            'description': 'A sustainable tourism booking platform focusing on eco-friendly accommodations and experiences. The project included a comprehensive search system, booking management, review system, and host dashboard.',
            'image': 'https://images.pexels.com/photos/2166553/pexels-photo-2166553.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/2ecc71/ffffff?text=Travel+Platform',
            'external_image': True,
            'category': 'Web Development',
            'client': 'EcoTravel Collective',
            'completion_date': 'April 2025',
            'technologies': ['Node.js', 'Express', 'MongoDB', 'Vue.js', 'Mapbox API', 'Digital Ocean'],
            'website': 'https://ecotravel.example.com'
        },
        {
            'title': 'FinBuddy Personal Finance App',
            'description': 'A mobile application designed to help users track expenses, set budgets, and meet financial goals. The clean, intuitive interface makes complex financial data accessible and actionable.',
            'image': 'https://images.pexels.com/photos/6801648/pexels-photo-6801648.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/f1c40f/ffffff?text=Finance+App',
            'external_image': True,
            'category': 'UI/UX Design',
            'client': 'FinTech Innovations',
            'completion_date': 'December 2024',
            'technologies': ['Figma', 'Sketch', 'Protopie', 'Zeplin', 'After Effects'],
            'website': 'https://finbuddy.example.com'
        },
        {
            'title': 'Artisan Cafe Brand Identity',
            'description': 'A comprehensive branding package for a new chain of specialty coffee shops. The project included logo design, packaging, interior design concepts, menu layouts, and marketing materials.',
            'image': 'https://images.pexels.com/photos/1002740/pexels-photo-1002740.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/e67e22/ffffff?text=Cafe+Branding',
            'external_image': True,
            'category': 'Branding',
            'client': 'Artisan Coffee Ventures',
            'completion_date': 'October 2024',
            'technologies': ['Adobe Illustrator', 'Adobe Photoshop', 'InDesign', 'Cinema 4D'],
            'website': 'https://artisancafe.example.com'
        },
        {
            'title': 'MediConnect Patient Portal',
            'description': 'A secure healthcare platform connecting patients with medical providers. This HIPAA-compliant system includes appointment scheduling, secure messaging, prescription management, and medical record access.',
            'image': 'https://images.pexels.com/photos/5327585/pexels-photo-5327585.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/1abc9c/ffffff?text=Healthcare+Portal',
            'external_image': True,
            'category': 'Web Development',
            'client': 'MediConnect Health Systems',
            'completion_date': 'May 2025',
            'technologies': ['Angular', 'Node.js', 'PostgreSQL', 'Azure', 'OAuth 2.0'],
            'website': 'https://mediconnect.example.com'
        },
        {
            'title': 'Global Observer News Blog',
            'description': 'A modern, responsive news blog website designed to deliver global insights and analysis. The clean, organized layout emphasizes readability and content discovery, featuring curated articles and trending topics.',
            'image': 'https://images.pexels.com/photos/518543/pexels-photo-518543.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/95a5a6/ffffff?text=News+Blog',
            'external_image': True,
            'category': 'Web Development',
            'client': 'Global Media Group',
            'completion_date': 'June 2025',
            'technologies': ['WordPress', 'Elementor', 'PHP', 'MySQL', 'JavaScript', 'AWS'],
            'website': 'https://globalobserver.example.com'
        },
        {
            'title': 'EduLearn Online Platform',
            'description': 'A comprehensive e-learning platform designed to deliver interactive educational content to students worldwide. The system includes course management, progress tracking, interactive assessments, and community features.',
            'image': 'https://images.pexels.com/photos/5905700/pexels-photo-5905700.jpeg?auto=compress&cs=tinysrgb&w=1000',
            'fallback_image': 'https://via.placeholder.com/800x500/3498db/ffffff?text=Learning+Platform',
            'external_image': True,
            'category': 'Web Development',
            'client': 'EduLearn International',
            'completion_date': 'August 2025',
            'technologies': ['React', 'Node.js', 'MongoDB', 'Express', 'WebRTC', 'Google Cloud'],
            'website': 'https://edulearn.example.com'
        }
    ]
    return projects

def about(request):
    team_members = [
        {
            'name': 'Akash',
            'role': 'Full Stack Developer',
            'bio': 'Passionate full-stack developer with expertise in creating responsive web applications using modern frameworks and tools.',
            'image': 'images/profile.jpg',
            'education': [
                {'degree': 'B.Tech in Computer Science', 'institution': 'Anna University', 'year': '2021-2025'},
                {'degree': 'Web Development Bootcamp', 'institution': 'Coding Academy', 'year': '2023'}
            ],
            'experience': [
                {'position': 'Full Stack Developer', 'company': 'TechSolutions Inc.', 'duration': '2022-Present', 
                 'description': 'Developing and maintaining web applications for clients across various industries.'},
                {'position': 'Web Development Intern', 'company': 'InnovateTech', 'duration': '2021-2022',
                 'description': 'Assisted in front-end development and UI/UX design for company projects.'}
            ],
            'skills': ['Python', 'Django', 'JavaScript', 'React', 'Node.js', 'SQL', 'Docker', 'AWS']
        },
        {
            'name': 'Bhargavi',
            'role': 'UI/UX Designer & Developer',
            'bio': 'Creative designer with a strong focus on user experience and interface design, combining aesthetics with functionality.',
            'image': 'images/profile2.jpg',
            'education': [
                {'degree': 'B.Tech in Computer Science', 'institution': 'Anna University', 'year': '2021-2025'},
                {'degree': 'Web Development Bootcamp', 'institution': 'Coding Academy', 'year': '2023'}
            ],
            'experience': [
                {'position': 'UI/UX Designer', 'company': 'CreativeMinds Studio', 'duration': '2023-Present',
                 'description': 'Creating user-centered designs and interfaces for web and mobile applications.'},
                {'position': 'Design Intern', 'company': 'VisualCrafts', 'duration': '2022-2023',
                 'description': 'Collaborated on brand identity projects and assisted with website redesigns.'}
            ],
            'skills': ['UI Design', 'UX Research', 'Figma', 'Adobe XD', 'HTML/CSS', 'JavaScript', 'Prototyping', 'Wireframing']
        }
    ]
    return render(request, 'core/about.html', {'section': 'about', 'team_members': team_members})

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

def portfolio(request):
    projects = get_portfolio_projects()
    return render(request, 'core/portfolio.html', {'section': 'portfolio', 'projects': projects})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()

            # Decide which email to send to based on user preference
            recipient_email = 'akashcse018@gmail.com' if contact_message.preferred_contact == 'email1' else 'rbhargavi846@gmail.com'

            # Send email notification
            email_body = f'Name: {contact_message.name}\n'
            email_body += f'Email: {contact_message.email}\n'
            email_body += f'Inquiry Type: {contact_message.get_inquiry_type_display()}\n'
            if contact_message.pricing_plan:
                email_body += f'Pricing Plan: {contact_message.get_pricing_plan_display()}\n'
            email_body += f'Message: {contact_message.message}'

            send_mail(
                f'New Contact Form Submission: {contact_message.subject}',
                email_body,
                settings.DEFAULT_FROM_EMAIL,
                [recipient_email],
                fail_silently=False,
            )

            messages.success(request, 'Your message has been sent successfully!')
            return redirect(reverse('contact'))
    else:
        # Pre-fill form with pricing plan from GET parameter
        initial_data = {}
        plan = request.GET.get('plan')
        if plan in ['basic', 'professional', 'custom']:
            initial_data['pricing_plan'] = plan
        form = ContactForm(initial=initial_data)

    return render(request, 'core/contact.html', {'section': 'contact', 'form': form})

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
