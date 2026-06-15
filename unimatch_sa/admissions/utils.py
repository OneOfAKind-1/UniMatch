"""
utils.py — Utility functions for UniMatch SA.

Contains:
- APS conversion logic (mark → points)
- APS total calculator
- Course qualification checker
"""


# ─────────────────────────────────────────────
# APS CONVERSION TABLE
# ─────────────────────────────────────────────
# Maps percentage ranges to APS points as per South African NSC standards.
APS_TABLE = [
    (90, 100, 8),
    (80, 89,  7),
    (70, 79,  6),
    (60, 69,  5),
    (50, 59,  4),
    (40, 49,  3),
    (30, 39,  2),
    (0,  29,  1),
]


def mark_to_aps(mark: int) -> int:
    """
    Convert a percentage mark to an APS point value.

    Args:
        mark (int): Percentage mark between 0 and 100.

    Returns:
        int: APS point value between 1 and 8.

    Example:
        >>> mark_to_aps(85)
        7
        >>> mark_to_aps(55)
        4
    """
    # Clamp the mark to valid range
    mark = max(0, min(100, int(mark)))

    for low, high, points in APS_TABLE:
        if low <= mark <= high:
            return points

    return 1  # Default fallback


def calculate_aps(subject_marks: dict) -> dict:
    """
    Calculate a student's total APS score from a dictionary of subject marks.

    Note: Life Orientation (LO) is typically counted as half or excluded
    by many universities. We include it here but flag it.

    Args:
        subject_marks (dict): A dict of {subject_name: percentage_mark}
            e.g. {'Mathematics': 75, 'English': 68, 'Life Orientation': 80}

    Returns:
        dict: {
            'total_aps': int,
            'subject_points': {subject: points},
            'subject_marks': {subject: mark},
            'count': int
        }

    Example:
        >>> result = calculate_aps({'Mathematics': 85, 'English': 70})
        >>> result['total_aps']
        13
    """
    subject_points = {}
    total = 0

    for subject, mark in subject_marks.items():
        try:
            mark_int = int(mark)
        except (ValueError, TypeError):
            continue

        points = mark_to_aps(mark_int)
        subject_points[subject] = points

        # Life Orientation is excluded from APS at many universities
        # We still calculate it but note it separately
        if 'life orientation' not in subject.lower():
            total += points

    return {
        'total_aps': total,
        'subject_points': subject_points,
        'subject_marks': subject_marks,
        'count': len(subject_points),
    }


def check_course_qualification(student_aps: int, student_subjects: dict, course) -> dict:
    """
    Check if a student qualifies for a specific course.

    Args:
        student_aps (int): Student's total APS score.
        student_subjects (dict): {subject_name: aps_points}
        course: A Course model instance.

    Returns:
        dict: {
            'qualifies': bool,
            'nearly_qualifies': bool,     # within 5 APS points
            'aps_gap': int,               # how many APS points short (0 if qualifies)
            'missing_subjects': list,      # subjects that don't meet requirements
            'subject_gaps': dict,          # {subject: points_needed}
        }
    """
    # Check overall APS
    aps_gap = max(0, course.minimum_aps - student_aps)
    aps_ok = student_aps >= course.minimum_aps
    nearly_qualifies = 0 < aps_gap <= 5

    # Check subject requirements
    required = course.get_required_subjects_dict()
    missing_subjects = []
    subject_gaps = {}

    for req_subject, req_points in required.items():
        # Try to find a matching subject (case-insensitive partial match)
        student_points = _find_subject_points(student_subjects, req_subject)

        if student_points is None:
            missing_subjects.append(req_subject)
            subject_gaps[req_subject] = req_points
        elif student_points < req_points:
            missing_subjects.append(req_subject)
            subject_gaps[req_subject] = req_points - student_points

    subjects_ok = len(missing_subjects) == 0
    qualifies = aps_ok and subjects_ok

    return {
        'qualifies': qualifies,
        'nearly_qualifies': nearly_qualifies and len(missing_subjects) <= 1,
        'aps_gap': aps_gap,
        'missing_subjects': missing_subjects,
        'subject_gaps': subject_gaps,
        'course': course,
    }


def _find_subject_points(student_subjects: dict, required_subject: str):
    """
    Find APS points for a required subject, using partial case-insensitive matching.

    Args:
        student_subjects (dict): {subject_name: aps_points}
        required_subject (str): Subject to look up.

    Returns:
        int or None: Points achieved, or None if not found.
    """
    req_lower = required_subject.lower().strip()

    for student_subject, points in student_subjects.items():
        if req_lower in student_subject.lower() or student_subject.lower() in req_lower:
            return int(points)

    return None


def get_aps_level_description(aps: int) -> str:
    """
    Return a friendly description of the student's APS score level.

    Args:
        aps (int): Total APS score.

    Returns:
        str: Descriptive message.
    """
    if aps >= 40:
        return "Excellent! You qualify for most competitive programmes."
    elif aps >= 33:
        return "Great score! Many university programmes are within your reach."
    elif aps >= 26:
        return "Good standing. You qualify for a range of degree and diploma programmes."
    elif aps >= 20:
        return "You meet minimum requirements for several programmes. Consider diplomas too."
    else:
        return "Consider improving your marks or exploring alternative qualifications."


# ─────────────────────────────────────────────
# STANDARD SA SUBJECTS (for the form)
# ─────────────────────────────────────────────
STANDARD_SUBJECTS = [
    'English Home Language',
    'English First Additional Language',
    'Afrikaans Home Language',
    'Afrikaans First Additional Language',
    'isiZulu Home Language',
    'Mathematics',
    'Mathematical Literacy',
    'Physical Sciences',
    'Life Sciences',
    'Geography',
    'History',
    'Accounting',
    'Business Studies',
    'Economics',
    'Life Orientation',
    'Computer Applications Technology',
    'Information Technology',
    'Visual Arts',
    'Music',
    'Drama',
    'Tourism',
    'Agricultural Sciences',
    'Consumer Studies',
    'Engineering Graphics and Design',
    'Civil Technology',
    'Electrical Technology',
    'Mechanical Technology',
]
