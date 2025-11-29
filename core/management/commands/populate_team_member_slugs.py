from django.core.management.base import BaseCommand
from core.models import TeamMember
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Populate missing slugs for existing team members'

    def handle(self, *args, **options):
        team_members = TeamMember.objects.filter(slug__isnull=True) | TeamMember.objects.filter(slug='')
        
        if not team_members.exists():
            self.stdout.write(self.style.SUCCESS('All team members already have slugs!'))
            return
        
        updated_count = 0
        for member in team_members:
            member.slug = slugify(member.name)
            try:
                member.save()
                updated_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Updated: {member.name} -> {member.slug}')
                )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'✗ Failed to update {member.name}: {str(e)}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\nSuccessfully updated {updated_count} team members with slugs!')
        )
