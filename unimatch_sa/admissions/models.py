"""
Models for UniMatch SA.

These models store all the data about:
- Universities and their faculties
- Courses and their APS requirements
- Student profiles and their subject results
"""

from django.db import models


# ─────────────────────────────────────────────
# UNIVERSITY MODEL
# ─────────────────────────────────────────────
class University(models.Model):
    """
    Represents a South African university.
    Each university can have multiple faculties.
    """
    PROVINCE_CHOICES = [
        ('WC', 'Western Cape'),
        ('GP', 'Gauteng'),
        ('KZN', 'KwaZulu-Natal'),
        ('EC', 'Eastern Cape'),
        ('NC', 'Northern Cape'),
        ('FS', 'Free State'),
        ('LP', 'Limpopo'),
        ('NW', 'North West'),
        ('MP', 'Mpumalanga'),
    ]

    name = models.CharField(max_length=200, help_text="Full name of the university")
    abbreviation = models.CharField(max_length=20, blank=True, help_text="Short code e.g. UCT, UJ")
    province = models.CharField(max_length=3, choices=PROVINCE_CHOICES)
    website = models.URLField(blank=True, help_text="University website URL")
    description = models.TextField(blank=True, help_text="Brief description of the university")
    logo_url = models.URLField(blank=True, help_text="URL to university logo image")

    class Meta:
        verbose_name_plural = "Universities"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_province_display_name(self):
        return dict(self.PROVINCE_CHOICES).get(self.province, self.province)


# ─────────────────────────────────────────────
# FACULTY MODEL
# ─────────────────────────────────────────────
class Faculty(models.Model):
    """
    Represents a faculty within a university.
    e.g., Faculty of Engineering, Faculty of Health Sciences
    """
    university = models.ForeignKey(
        University,
        on_delete=models.CASCADE,
        related_name='faculties'
    )
    name = models.CharField(max_length=200, help_text="Faculty name")
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Faculties"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} — {self.university.name}"


# ─────────────────────────────────────────────
# COURSE MODEL
# ─────────────────────────────────────────────
class Course(models.Model):
    """
    Represents a degree/diploma offered by a faculty.
    Includes minimum APS and subject requirements.

    required_subjects is stored as a JSON-style string like:
    "Mathematics:5,English:4,Physical Sciences:4"
    """
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name='courses'
    )
    course_name = models.CharField(max_length=200)
    minimum_aps = models.PositiveIntegerField(help_text="Minimum APS score required")
    required_subjects = models.TextField(
        blank=True,
        help_text="Format: SubjectName:MinPoints,SubjectName:MinPoints (e.g. Mathematics:5,English:4)"
    )
    description = models.TextField(blank=True)
    duration_years = models.PositiveIntegerField(default=3, help_text="Duration in years")

    class Meta:
        ordering = ['course_name']

    def __str__(self):
        return f"{self.course_name} ({self.faculty.university.abbreviation})"

    def get_required_subjects_dict(self):
        """
        Parses the required_subjects string into a dictionary.
        Returns: {'Mathematics': 5, 'English': 4}
        """
        if not self.required_subjects:
            return {}
        result = {}
        for item in self.required_subjects.split(','):
            item = item.strip()
            if ':' in item:
                subject, points = item.split(':', 1)
                try:
                    result[subject.strip()] = int(points.strip())
                except ValueError:
                    pass
        return result


# ─────────────────────────────────────────────
# STUDENT PROFILE MODEL
# ─────────────────────────────────────────────
class StudentProfile(models.Model):
    """
    Stores a student's basic information and calculated APS score.
    One student can have multiple SubjectResult entries.
    """
    full_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    aps_score = models.PositiveIntegerField(default=0, help_text="Calculated APS score")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} — APS: {self.aps_score}"


# ─────────────────────────────────────────────
# SUBJECT RESULT MODEL
# ─────────────────────────────────────────────
class SubjectResult(models.Model):
    """
    Stores individual subject marks and converted APS points for a student.
    """
    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE,
        related_name='subject_results'
    )
    subject_name = models.CharField(max_length=100)
    mark = models.PositiveIntegerField(help_text="Percentage mark (0–100)")
    aps_points = models.PositiveIntegerField(help_text="Converted APS points (1–8)")

    class Meta:
        ordering = ['subject_name']

    def __str__(self):
        return f"{self.subject_name}: {self.mark}% = {self.aps_points} pts"
