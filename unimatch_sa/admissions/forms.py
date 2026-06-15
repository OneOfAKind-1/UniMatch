"""
forms.py — Django forms for UniMatch SA.

StudentResultForm collects:
- Student personal info (name, email)
- Up to 7 subject marks (Grade 12 typically has 7 subjects)
"""

from django import forms
from .utils import STANDARD_SUBJECTS

# Build subject choices for dropdowns
SUBJECT_CHOICES = [('', '— Select Subject —')] + [(s, s) for s in STANDARD_SUBJECTS]


class SubjectEntryForm(forms.Form):
    """
    A single subject + mark pair.
    Used inside a formset or rendered multiple times.
    """
    subject_name = forms.ChoiceField(
        choices=SUBJECT_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select subject-select',
            'aria-label': 'Select subject',
        })
    )
    mark = forms.IntegerField(
        required=False,
        min_value=0,
        max_value=100,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0–100',
            'min': '0',
            'max': '100',
        })
    )

    def clean(self):
        cleaned = super().clean()
        subject = cleaned.get('subject_name')
        mark = cleaned.get('mark')

        # Both must be provided together or both empty
        if subject and mark is None:
            self.add_error('mark', 'Please enter a mark for this subject.')
        if mark is not None and not subject:
            self.add_error('subject_name', 'Please select a subject.')

        return cleaned


class StudentResultForm(forms.Form):
    """
    Main form for student info + 7 subject marks.
    """

    # ── Personal Info ──────────────────────────────
    full_name = forms.CharField(
        max_length=200,
        label="Full Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g. Thabo Nkosi',
            'autocomplete': 'name',
        })
    )

    email = forms.EmailField(
        required=False,
        label="Email Address (optional)",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g. thabo@gmail.com',
            'autocomplete': 'email',
        })
    )

    # ── Subject 1 ──────────────────────────────────
    subject_1 = forms.ChoiceField(
        choices=SUBJECT_CHOICES, required=True, label="Subject 1",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mark_1 = forms.IntegerField(
        min_value=0, max_value=100, required=True, label="Mark (%)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0–100', 'min': '0', 'max': '100'})
    )

    # ── Subject 2 ──────────────────────────────────
    subject_2 = forms.ChoiceField(
        choices=SUBJECT_CHOICES, required=True, label="Subject 2",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mark_2 = forms.IntegerField(
        min_value=0, max_value=100, required=True, label="Mark (%)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0–100', 'min': '0', 'max': '100'})
    )

    # ── Subject 3 ──────────────────────────────────
    subject_3 = forms.ChoiceField(
        choices=SUBJECT_CHOICES, required=True, label="Subject 3",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mark_3 = forms.IntegerField(
        min_value=0, max_value=100, required=True, label="Mark (%)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0–100', 'min': '0', 'max': '100'})
    )

    # ── Subject 4 ──────────────────────────────────
    subject_4 = forms.ChoiceField(
        choices=SUBJECT_CHOICES, required=True, label="Subject 4",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mark_4 = forms.IntegerField(
        min_value=0, max_value=100, required=True, label="Mark (%)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0–100', 'min': '0', 'max': '100'})
    )

    # ── Subject 5 ──────────────────────────────────
    subject_5 = forms.ChoiceField(
        choices=SUBJECT_CHOICES, required=True, label="Subject 5",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mark_5 = forms.IntegerField(
        min_value=0, max_value=100, required=True, label="Mark (%)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0–100', 'min': '0', 'max': '100'})
    )

    # ── Subject 6 ──────────────────────────────────
    subject_6 = forms.ChoiceField(
        choices=SUBJECT_CHOICES, required=True, label="Subject 6",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mark_6 = forms.IntegerField(
        min_value=0, max_value=100, required=True, label="Mark (%)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0–100', 'min': '0', 'max': '100'})
    )

    # ── Subject 7 (Life Orientation — usually compulsory) ──
    subject_7 = forms.ChoiceField(
        choices=SUBJECT_CHOICES, required=False, label="Subject 7 (optional)",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mark_7 = forms.IntegerField(
        min_value=0, max_value=100, required=False, label="Mark (%)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0–100', 'min': '0', 'max': '100'})
    )

    def get_subject_marks(self):
        """
        Extract a clean dictionary of {subject_name: mark} from the form data.
        Skips empty entries.
        """
        data = self.cleaned_data
        result = {}
        for i in range(1, 8):
            subject = data.get(f'subject_{i}', '').strip()
            mark = data.get(f'mark_{i}')
            if subject and mark is not None:
                result[subject] = mark
        return result

    def clean(self):
        cleaned = super().clean()

        # Collect non-empty subjects and check for duplicates
        subjects_seen = []
        for i in range(1, 8):
            subj = cleaned.get(f'subject_{i}', '')
            if subj:
                if subj in subjects_seen:
                    self.add_error(f'subject_{i}', f'"{subj}" has already been entered.')
                else:
                    subjects_seen.append(subj)

        return cleaned
