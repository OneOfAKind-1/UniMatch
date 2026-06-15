"""
views.py — All views for UniMatch SA.

Views:
1. home           → Landing page
2. calculator     → APS entry form
3. results        → Qualification results
4. universities   → Browse all universities
5. courses        → Browse/filter all courses
6. about          → About the system
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import University, Faculty, Course, StudentProfile, SubjectResult
from .forms import StudentResultForm
from .utils import calculate_aps, check_course_qualification, get_aps_level_description, mark_to_aps


# ─────────────────────────────────────────────
# HOME PAGE
# ─────────────────────────────────────────────
def home(request):
    """
    Landing page. Shows:
    - Hero section with value proposition
    - Stats (university count, course count)
    - How it works steps
    - CTA to start the calculator
    """
    context = {
        'university_count': University.objects.count(),
        'course_count': Course.objects.count(),
        'faculty_count': Faculty.objects.count(),
    }
    return render(request, 'admissions/home.html', context)


# ─────────────────────────────────────────────
# APS CALCULATOR PAGE
# ─────────────────────────────────────────────
def calculator(request):
    """
    APS Calculator page.

    GET  → Display the blank form.
    POST → Process marks, calculate APS, save to session, redirect to results.
    """
    if request.method == 'POST':
        form = StudentResultForm(request.POST)

        if form.is_valid():
            # 1. Get subject → mark dictionary
            subject_marks = form.get_subject_marks()

            if len(subject_marks) < 3:
                messages.error(request, 'Please enter at least 3 subjects to calculate your APS.')
                return render(request, 'admissions/calculator.html', {'form': form})

            # 2. Calculate APS
            aps_result = calculate_aps(subject_marks)

            # 3. Save student profile to database
            profile = StudentProfile.objects.create(
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data.get('email', ''),
                aps_score=aps_result['total_aps'],
            )

            # 4. Save each subject result
            for subject, mark in subject_marks.items():
                SubjectResult.objects.create(
                    student=profile,
                    subject_name=subject,
                    mark=mark,
                    aps_points=aps_result['subject_points'].get(subject, 0),
                )

            # 5. Store profile ID in session so results page can access it
            request.session['student_profile_id'] = profile.id
            request.session['subject_marks'] = subject_marks
            request.session['aps_result'] = aps_result

            return redirect('results')

        else:
            messages.error(request, 'Please correct the errors below.')

    else:
        form = StudentResultForm()

    return render(request, 'admissions/calculator.html', {'form': form})


# ─────────────────────────────────────────────
# RESULTS PAGE
# ─────────────────────────────────────────────
def results(request):
    """
    Results page — shows:
    - APS score and breakdown
    - Qualified universities
    - Qualified courses
    - Nearly qualifying courses with gap advice
    """
    profile_id = request.session.get('student_profile_id')

    if not profile_id:
        messages.warning(request, 'Please complete the APS calculator first.')
        return redirect('calculator')

    profile = get_object_or_404(StudentProfile, id=profile_id)
    subject_results = profile.subject_results.all()

    # Build dict of {subject_name: aps_points} for qualification checking
    student_subjects = {
        sr.subject_name: sr.aps_points
        for sr in subject_results
    }

    student_aps = profile.aps_score
    aps_level = get_aps_level_description(student_aps)

    # ── Check all courses ──────────────────────────────
    all_courses = Course.objects.select_related('faculty', 'faculty__university').all()

    qualified_courses = []
    nearly_courses = []

    for course in all_courses:
        check = check_course_qualification(student_aps, student_subjects, course)
        if check['qualifies']:
            qualified_courses.append({
                'course': course,
                'check': check,
            })
        elif check['nearly_qualifies']:
            nearly_courses.append({
                'course': course,
                'check': check,
                'aps_gap': check['aps_gap'],
                'subject_gaps': check['subject_gaps'],
            })

    # Sort nearly by aps_gap ascending (closest first)
    nearly_courses.sort(key=lambda x: x['aps_gap'])

    # ── Extract qualified universities and faculties ──
    qualified_university_ids = set()
    qualified_faculty_ids = set()

    for item in qualified_courses:
        qualified_university_ids.add(item['course'].faculty.university.id)
        qualified_faculty_ids.add(item['course'].faculty.id)

    qualified_universities = University.objects.filter(id__in=qualified_university_ids)
    qualified_faculties = Faculty.objects.filter(id__in=qualified_faculty_ids)

    context = {
        'profile': profile,
        'subject_results': subject_results,
        'student_aps': student_aps,
        'aps_level': aps_level,
        'qualified_courses': qualified_courses,
        'nearly_courses': nearly_courses[:10],  # Show top 10 near-misses
        'qualified_universities': qualified_universities,
        'qualified_faculties': qualified_faculties,
        'qualified_count': len(qualified_courses),
        'nearly_count': len(nearly_courses),
    }

    return render(request, 'admissions/results.html', context)


# ─────────────────────────────────────────────
# UNIVERSITIES LIST PAGE
# ─────────────────────────────────────────────
def universities(request):
    """
    Browse all universities.
    Supports filtering by province.
    """
    province_filter = request.GET.get('province', '')
    all_universities = University.objects.prefetch_related('faculties__courses')

    if province_filter:
        all_universities = all_universities.filter(province=province_filter)

    # Province choices for filter dropdown
    province_choices = University.PROVINCE_CHOICES

    context = {
        'universities': all_universities,
        'province_filter': province_filter,
        'province_choices': province_choices,
    }
    return render(request, 'admissions/universities.html', context)


# ─────────────────────────────────────────────
# SINGLE UNIVERSITY DETAIL PAGE
# ─────────────────────────────────────────────
def university_detail(request, pk):
    """
    Detail view for a single university — shows faculties and courses.
    """
    university = get_object_or_404(University, pk=pk)
    faculties = university.faculties.prefetch_related('courses').all()

    context = {
        'university': university,
        'faculties': faculties,
    }
    return render(request, 'admissions/university_detail.html', context)


# ─────────────────────────────────────────────
# COURSES LIST PAGE
# ─────────────────────────────────────────────
def courses(request):
    """
    Browse all courses with optional APS filter.
    """
    aps_filter = request.GET.get('aps', '')
    search_query = request.GET.get('q', '')

    all_courses = Course.objects.select_related('faculty', 'faculty__university').all()

    if aps_filter:
        try:
            aps_val = int(aps_filter)
            all_courses = all_courses.filter(minimum_aps__lte=aps_val)
        except ValueError:
            pass

    if search_query:
        all_courses = all_courses.filter(course_name__icontains=search_query)

    context = {
        'courses': all_courses,
        'aps_filter': aps_filter,
        'search_query': search_query,
    }
    return render(request, 'admissions/courses.html', context)


# ─────────────────────────────────────────────
# ABOUT PAGE
# ─────────────────────────────────────────────
def about(request):
    """About UniMatch SA page."""
    return render(request, 'admissions/about.html', {})
