"""
management/commands/load_sample_data.py

Custom Django management command to populate the database
with South African university sample data.

Usage:
    python manage.py load_sample_data
"""

from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Load sample South African university data into the database'

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING('\n🎓 UniMatch SA — Loading Sample Data\n'))

        self.stdout.write('  Loading universities, faculties, and courses...')

        try:
            call_command('loaddata', 'sample_data', verbosity=0)
            self.stdout.write(self.style.SUCCESS(
                '  ✅ Sample data loaded successfully!\n'
            ))
            self.stdout.write('  The following universities have been added:')
            unis = [
                'University of Cape Town (UCT)',
                'University of the Witwatersrand (Wits)',
                'University of Pretoria (UP)',
                'Stellenbosch University (SU)',
                'University of KwaZulu-Natal (UKZN)',
                'University of Johannesburg (UJ)',
                'Nelson Mandela University (NMU)',
                'Sol Plaatje University (SPU)',
                'Tshwane University of Technology (TUT)',
                'Cape Peninsula University of Technology (CPUT)',
            ]
            for uni in unis:
                self.stdout.write(f'    • {uni}')

            self.stdout.write(self.style.SUCCESS(
                '\n  🚀 You can now run: python manage.py runserver\n'
                '  Then visit: http://127.0.0.1:8000/\n'
            ))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'  ❌ Error loading data: {e}'))
            self.stdout.write(
                '  Make sure you have run migrations first:\n'
                '    python manage.py makemigrations\n'
                '    python manage.py migrate\n'
            )
