"""
admin.py — Register all UniMatch SA models in the Django admin panel.

Access via: /admin/
"""

from django.contrib import admin
from .models import University, Faculty, Course, StudentProfile, SubjectResult


# ─────────────────────────────────────────────
# INLINE CLASSES (show related data on same page)
# ─────────────────────────────────────────────

class FacultyInline(admin.TabularInline):
    """Show faculties directly on University admin page."""
    model = Faculty
    extra = 1


class CourseInline(admin.TabularInline):
    """Show courses directly on Faculty admin page."""
    model = Course
    extra = 1


class SubjectResultInline(admin.TabularInline):
    """Show subject results on StudentProfile admin page."""
    model = SubjectResult
    extra = 0
    readonly_fields = ('aps_points',)


# ─────────────────────────────────────────────
# UNIVERSITY ADMIN
# ─────────────────────────────────────────────
@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ('name', 'abbreviation', 'province', 'website')
    list_filter = ('province',)
    search_fields = ('name', 'abbreviation')
    inlines = [FacultyInline]


# ─────────────────────────────────────────────
# FACULTY ADMIN
# ─────────────────────────────────────────────
@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('name', 'university')
    list_filter = ('university',)
    search_fields = ('name',)
    inlines = [CourseInline]


# ─────────────────────────────────────────────
# COURSE ADMIN
# ─────────────────────────────────────────────
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'faculty', 'minimum_aps', 'duration_years')
    list_filter = ('faculty__university', 'minimum_aps')
    search_fields = ('course_name',)


# ─────────────────────────────────────────────
# STUDENT PROFILE ADMIN
# ─────────────────────────────────────────────
@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'aps_score', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('full_name', 'email')
    readonly_fields = ('created_at',)
    inlines = [SubjectResultInline]


# ─────────────────────────────────────────────
# SUBJECT RESULT ADMIN
# ─────────────────────────────────────────────
@admin.register(SubjectResult)
class SubjectResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject_name', 'mark', 'aps_points')
    list_filter = ('subject_name',)
    search_fields = ('subject_name', 'student__full_name')
