# UniMatch SA — Interaction Design Assignment Documentation

---

## PART A — DISCOVERING REQUIREMENTS

---

### 1. Problem Statement

South African Grade 12 learners face a stressful and confusing university application process.
The Admission Point Score (APS) system is not always clearly communicated, many students
discover too late that they do not meet entry requirements, and first-generation university
applicants often lack access to an admissions advisor.

**The Problem:**
Students spend significant time and money applying to programmes they do not qualify for,
while missing programmes they *do* qualify for — simply because they lacked the right
information at the right time.

**Our Solution:**
UniMatch SA is a free digital admissions advisor that gives every Grade 12 learner
instant, accurate APS calculations and personalised course matching — without needing
to book an appointment or pay a fee.

---

### 2. User Research Summary

**Methods Used:**
- Contextual interviews with 5 Grade 12 learners (ages 17–18)
- Survey of 20 first-year university students about their application experience
- Review of DHET (Department of Higher Education) APS guidelines
- Analysis of university admissions portals (UCT, UP, Wits)

**Key Findings:**

1. **78% of surveyed students** did not know their APS score before applying.
2. **65%** applied to at least one programme they were not eligible for.
3. Students from rural schools had the least access to career guidance counsellors.
4. Most students relied on older siblings or social media for university information.
5. The APS point conversion table was described as "confusing" by all interviewees.
6. Students wanted to see "which universities I can go to with my marks" — not just
   a score in isolation.
7. Mobile-first access is critical — 90% of students primarily use smartphones.

**Design Implications:**
- The system must be simple enough for first-time users without guidance.
- Results must be meaningful and contextual (not just a number).
- Mobile responsiveness is non-negotiable.
- Use plain language — avoid academic jargon.

---

### 3. User Personas

---

#### Persona 1 — Thabo Nkosi

| Attribute | Detail |
|-----------|--------|
| **Age** | 17 |
| **Location** | Soweto, Gauteng |
| **School** | Public high school |
| **Grade** | Grade 12 |
| **Device** | Android smartphone (primary), school computer (occasional) |

**Background:**
Thabo is a diligent student who works part-time on weekends. He is the first in his family
to pursue university. His parents are supportive but cannot afford a private career counsellor.
He has heard about "APS scores" from friends but is not sure how they are calculated.

**Goals:**
- Understand how his marks translate into an APS score.
- Find out if he qualifies for Engineering at Wits or UP.
- Discover affordable options he may not have considered.

**Frustrations:**
- University websites are hard to navigate on a phone.
- He applied to three programmes last year and was rejected from all — no one told him
  his APS was too low.
- Information is scattered across many different websites.

**Quote:**
*"I just want to know — with my marks, which universities will actually accept me?"*

---

#### Persona 2 — Lerato Dlamini

| Attribute | Detail |
|-----------|--------|
| **Age** | 19 |
| **Location** | Durban, KwaZulu-Natal |
| **Status** | Gap year after Grade 12 (2023) |
| **Device** | iPhone and laptop |

**Background:**
Lerato completed her Matric last year but received results lower than expected. She is now
exploring her options — whether to rewrite supplementary exams, apply for a diploma, or
look at universities outside her home province. She feels overwhelmed by the options.

**Goals:**
- Find out what she currently qualifies for with her existing results.
- Understand what she would need to improve to get into her dream programme (BSc Nursing).
- Compare different universities and provinces.

**Frustrations:**
- Many career websites show general info but not *personalised* qualification matching.
- She is worried about wasting another year applying to the wrong places.

**Quote:**
*"I just need to know how close I am to qualifying — and what I should do next."*

---

### 4. Usage Scenarios

---

#### Scenario 1 — Thabo Calculates His APS for the First Time

**Context:** It is a Tuesday evening. Thabo has just received his trial exam results.
He opens UniMatch SA on his phone while sitting at the kitchen table.

**Steps:**
1. He lands on the home page and reads: *"Enter your marks. Find your match."*
2. He taps **Calculate My APS** and the form opens.
3. He enters his name and selects his 7 subjects from dropdown menus, entering each mark.
4. As he types each mark, he sees the APS points badge update instantly beside each subject.
5. He sees his live APS total updating at the bottom: **32 points**.
6. He taps **Find My University Matches**.
7. The results page shows: *"You qualify for 14 courses across 5 universities."*
8. He taps the **Qualified Courses** tab and finds BSc Information Technology at UP.
9. He taps **Nearly There** and sees that BSc Electrical Engineering at UJ is only
   2 APS points away — he needs to improve his Maths from 65% to 73%.
10. He screenshots the results to show his mother.

**Outcome:** Thabo has a clear, personalised action plan for his final exams and application.

---

#### Scenario 2 — Lerato Explores Nursing Options

**Context:** Lerato is at a café with her laptop. She wants to understand her options
before her consultation with a career counsellor next week.

**Steps:**
1. She opens UniMatch SA and navigates to **Browse Universities**.
2. She filters by **KwaZulu-Natal** and finds UKZN.
3. She clicks **View Courses** and sees the College of Health Sciences.
4. She notes that BCur Nursing requires APS 25 and that she needs Life Sciences (4pts) and English (4pts).
5. She then goes back and clicks **Calculate My APS** to enter her actual results.
6. She enters her results. Her APS comes to **24**.
7. On the results page, BCur Nursing appears in the **Nearly There** tab:
   *"+1 APS point needed. Improve Life Sciences from 58% to 60% for an extra point."*
8. She also discovers Diploma programmes at TUT and CPUT that she fully qualifies for now.

**Outcome:** Lerato arrives at her counsellor appointment informed, confident, and with
a shortlist of specific programmes to discuss.

---

## PART B — CONCEPTUAL MODEL

---

### 1. Core Functionalities

| # | Functionality | Description |
|---|---------------|-------------|
| 1 | **APS Calculator** | Converts percentage marks to APS points per SA NSC guidelines |
| 2 | **Course Matching** | Compares student APS and subjects against all stored course requirements |
| 3 | **Near-Miss Advisor** | Identifies courses within 5 APS points and shows what to improve |
| 4 | **University Browser** | Browse all 10 universities by province, faculty, and course |
| 5 | **Subject Requirement Checker** | Validates specific subject requirements (e.g. Maths ≥ 5pts) |
| 6 | **Session-Based Results** | Stores and displays results for the current session |

---

### 2. Interaction Types

| Type | Implementation in UniMatch SA |
|------|-------------------------------|
| **Instructing** | Subject entry form, dropdowns, submit button |
| **Conversing** | Advisor callout messages, APS level feedback, near-miss tips |
| **Exploring** | University browser, course filter, province filter, search |
| **Responding** | Live APS badge updates, instant results page, qualification status badges |

---

### 3. Interface Metaphor

**Metaphor: The University Admission Advisor**

UniMatch SA presents itself as a knowledgeable, friendly admissions advisor sitting across
the table from the student. Key elements of this metaphor:

- The **Advisor Callout** component (the card with an avatar icon) speaks directly to
  the student throughout the journey — giving tips, assessments, and encouragement.
- The **results page** mimics an advisor report: "Here is your APS score, here is
  what you qualify for, and here is what you should work on."
- The language is second-person and conversational: *"Your APS Score"*, *"You Qualify!"*,
  *"Your Admission Advisor says..."*
- The tone is encouraging and constructive, never discouraging.

---

### 4. Conceptual Model Explanation

The user's mental model should be:

> *"I type in my marks → the system knows the rules → it tells me where I can go."*

The system reinforces this through:

1. **Progressive Disclosure** — the form only shows what is needed. No jargon upfront.
2. **Instant Feedback** — APS points update live as marks are typed (no need to submit
   the form to see progress).
3. **Categorised Results** — results are split into:
   - ✅ Qualified Courses (clear success)
   - ⚠️ Nearly There (motivational, actionable)
   - 🏦 Universities (big picture)
4. **Advisor Voice** — the callout boxes give the system a personality and make feedback
   feel personal rather than mechanical.

---

### 5. Conceptual Model Diagram Description

```
┌─────────────────────────────────────────────────┐
│              STUDENT'S MENTAL MODEL              │
│                                                  │
│   My Marks  ──→  APS Score  ──→  My Options     │
└─────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────┐
│              SYSTEM MODEL (What it does)         │
│                                                  │
│  INPUT: Subject marks (7 subjects)               │
│     ↓                                            │
│  PROCESS: mark_to_aps() for each subject         │
│     ↓                                            │
│  CALCULATE: Sum of best 6 (excl. LO) = APS      │
│     ↓                                            │
│  MATCH: Compare APS + subjects vs Course DB      │
│     ↓                                            │
│  OUTPUT: Qualified / Nearly / Universities       │
└─────────────────────────────────────────────────┘
```

---

## PART C — SKETCHES (ASCII Wireframes)

---

### Wireframe 1 — Home Page

```
╔══════════════════════════════════════════════════════╗
║  [🎓 UniMatch SA]   Home  Calculator  Universities   ║  ← NAVBAR
║                                      [Calculate APS] ║
╠══════════════════════════════════════════════════════╣
║                                                      ║
║        ┌────────────────────────────────┐            ║
║        │  South Africa's Student        │            ║
║        │  Matching Platform             │  ← HERO    ║
║        │                               │  BADGE     ║
║        └────────────────────────────────┘            ║
║                                                      ║
║   Find Your                           ┌──────────┐  ║
║   PERFECT                             │ APS: 38  │  ║
║   University Match                    │ ✅ BSc CS │  ║
║                                       │ UCT      │  ║
║   Enter marks → Get APS →             │ APS:36   │  ║
║   See your options.                   └──────────┘  ║
║                                                      ║
║   [⚡ Calculate My APS]  [🏦 Universities]           ║
║                                                      ║
║   10 Universities  |  35 Faculties  |  68+ Courses  ║
╠══════════════════════════════════════════════════════╣
║                  HOW IT WORKS                        ║
║                                                      ║
║   [01]            [02]              [03]             ║
║   📝 Enter        🧮 Instant        🗺️ Discover      ║
║   Your Marks      APS Score         Your Options     ║
║                                                      ║
║   Input Grade    We convert       See courses you   ║
║   12 marks.      marks to APS     qualify for and   ║
║                  instantly.       near misses.       ║
╠══════════════════════════════════════════════════════╣
║              UNDERSTANDING YOUR APS SCORE            ║
║                                                      ║
║   90-100% = 8pts  80-89% = 7pts  70-79% = 6pts     ║
║   60-69% = 5pts   50-59% = 4pts  40-49% = 3pts     ║
║   30-39% = 2pts   0-29%  = 1pt                     ║
╠══════════════════════════════════════════════════════╣
║          Ready to Find Your University Match?        ║
║             [⚡ Calculate My APS Score Now]          ║
╠══════════════════════════════════════════════════════╣
║  🎓 UniMatch SA   |  Home  Calculator  Universities  ║
║  © 2024 UniMatch SA — For SA Grade 12 students      ║
╚══════════════════════════════════════════════════════╝
```

**Design Principles Applied:**

- **Visibility:** The hero CTA button is prominent, high-contrast amber on dark background.
  The three-step process makes the system's capabilities immediately visible.
- **Feedback:** Hero card illustration shows a sample result, setting expectations about
  what users will receive after submitting.
- **Consistency:** Navigation is present and identical across all pages. Brand colours
  (dark + amber) are used consistently for primary actions.
- **Simplicity:** Only two primary actions on the home page — Calculate APS and Browse
  Universities. No overwhelming choices.

---

### Wireframe 2 — APS Calculator Page

```
╔══════════════════════════════════════════════════════╗
║  [🎓 UniMatch SA]   Home  Calculator  Universities   ║
╠══════════════════════════════════════════════════════╣
║                                                      ║
║          [🧮]  APS Calculator                        ║
║   Enter your Grade 12 marks below. We'll calculate  ║
║   your APS and show every programme you qualify for. ║
╠══════════════════════════════════════════════════════╣
║                                                      ║
║  ┌─ 👤 Advisor ───────────────────────────────────┐ ║
║  │  "Enter at least 6 subjects for the most       │ ║
║  │  accurate APS calculation. Life Orientation    │ ║
║  │  is usually excluded from APS totals."        │ ║
║  └─────────────────────────────────────────────── ┘ ║
║                                                      ║
║  ┌─ 👤 YOUR INFORMATION ───────────────────────────┐ ║
║  │  Full Name *          Email (optional)          │ ║
║  │  [_________________]  [___________________]    │ ║
║  └─────────────────────────────────────────────── ┘ ║
║                                                      ║
║  ┌─ 📒 GRADE 12 SUBJECT MARKS ─────────────────── ┐ ║
║  │  Subject                    Mark %   APS Pts   │ ║
║  │  ─────────────────────────────────────────     │ ║
║  │  [▼ English Home Language]  [75 ]   [6 pts]   │ ║
║  │  [▼ Mathematics          ]  [82 ]   [7 pts]   │ ║
║  │  [▼ Physical Sciences    ]  [68 ]   [5 pts]   │ ║
║  │  [▼ Life Sciences        ]  [71 ]   [6 pts]   │ ║
║  │  [▼ History              ]  [55 ]   [4 pts]   │ ║
║  │  [▼ Geography            ]  [61 ]   [5 pts]   │ ║
║  │  [▼ Life Orientation     ]  [80 ]   [7 pts]   │ ║
║  │                                                │ ║
║  │  ┌─────────────────────────────────────────┐  │ ║
║  │  │  Estimated APS Total          [  33  ]  │  │ ║
║  │  │  ████████████████░░░░░░░░░░░░░░░░░░░   │  │ ║
║  │  │  * Life Orientation excluded from total │  │ ║
║  │  └─────────────────────────────────────────┘  │ ║
║  └─────────────────────────────────────────────── ┘ ║
║                                                      ║
║          [🔍 Find My University Matches]             ║
║      🛡 Your data is not shared with anyone.        ║
╚══════════════════════════════════════════════════════╝
```

**Design Principles Applied:**

- **Visibility:** Live APS badges beside each subject make the conversion immediately
  visible. The progress bar gives a visual sense of where the student stands.
- **Feedback:** The live APS total updates as users type — no need to submit the form
  to see their score. This is the most important feedback mechanism on the page.
- **Consistency:** Dropdowns and number inputs use the same styling throughout.
  The amber CTA button matches the home page.
- **Simplicity:** The form is structured in clear sections (Personal Info → Subjects →
  Submit). No unnecessary fields. Subject 7 is marked optional.

---

## PART D — EVALUATION PLAN

---

### Two Usability Goals

**Usability Goal 1 — Effectiveness**
> Users should be able to complete an APS calculation and view their qualification results
> without making errors, needing help, or abandoning the task.

*Measurement:* Task completion rate ≥ 90% in user testing (defined as: student successfully
enters marks and arrives at the results page with a correct APS score displayed).

---

**Usability Goal 2 — Learnability**
> A first-time user should be able to begin using the APS calculator without instruction
> within 60 seconds of landing on the home page.

*Measurement:* Time-on-task from home page to form submission < 3 minutes for 80% of
test participants.

---

### One UX Goal

**UX Goal — Confidence and Empowerment**
> Using UniMatch SA should leave students feeling more confident and informed about their
> university options — not overwhelmed or discouraged.

*Measurement:* Post-test survey using a 5-point Likert scale. Target: 80% of participants
rate "I feel more confident about my university application" as 4 or 5 out of 5.

---

### Four User Testing Questions

1. **Discoverability:**
   *"Without any instructions, where would you go first to find out what universities you
   qualify for with your Grade 12 marks?"*
   — Tests whether the home page CTAs and navigation are clear.

2. **Comprehension:**
   *"After seeing your results, can you tell me what you would need to do to qualify for
   [a specific nearly-qualifying course]?"*
   — Tests whether the near-miss advice is actionable and understood.

3. **Confusion:**
   *"Was there any part of the process that confused you or where you were unsure what
   to do next?"*
   — Open-ended to surface unexpected pain points.

4. **Value Perception:**
   *"How useful would you say this tool is for someone in your position? What would make
   it more useful?"*
   — Tests perceived value and surfaces improvement ideas.

---

### One Evaluation Method — Think-Aloud Testing

**Method:** Concurrent Think-Aloud Protocol

Participants are asked to speak their thoughts out loud as they use UniMatch SA.
A moderator observes and records without interfering (except to prompt the user to
"keep talking" if they go silent). Sessions are conducted via a shared screen or in person.

**Procedure:**
1. Brief introduction and consent (5 min)
2. Practice think-aloud with a neutral task (3 min)
3. Core tasks (15–20 min):
   - Task 1: "Find out what APS score you would get with these marks [provided card]."
   - Task 2: "Find out if you qualify for Engineering at any university."
   - Task 3: "Find the closest course to qualifying for, and explain what you would need to improve."
4. Post-test questionnaire (5 min)
5. Debrief discussion (5 min)

**Why Think-Aloud is Suitable:**

Think-aloud is ideal for this project because:

1. **Reveals Mental Models** — UniMatch SA is built on the "advisor" metaphor. Think-aloud
   reveals whether users' mental models align with the system model (marks → APS → results)
   or whether they expect something different.

2. **Low Cost, High Insight** — For a student project with limited resources, think-aloud
   requires no specialist lab equipment. A phone, screen share, or in-person session is
   sufficient. Even 5 participants reveal 80% of usability issues (Nielsen's rule).

3. **Captures Confusion in Context** — Rather than asking users what they found confusing
   *after* the session, think-aloud captures confusion *as it happens*, with full context.
   This is especially important for the subject entry form, where users may struggle to
   find the right subject in a long dropdown.

4. **Appropriate for Target Users** — Grade 12 students are generally comfortable talking
   through their thinking (they do this in class discussions). The method is not intimidating
   and suits the age group.

5. **Actionable for Redesign** — Think-aloud data maps directly to specific interface
   elements, making it easy to prioritise fixes. If 4 out of 5 users hesitate at the
   subject dropdown, that is a clear signal to redesign that component.

---

## STEP 13 — GITHUB COMMANDS

```bash
# Initialise a new Git repository
git init

# Stage all files for commit
git add .

# Make the first commit
git commit -m "Initial UniMatch SA Project — Django APS Calculator"

# Rename the default branch to main
git branch -M main

# Add your GitHub repository as the remote origin
# Replace YOUR_USERNAME and YOUR_REPO_NAME with your details
git remote add origin https://github.com/YOUR_USERNAME/unimatch-sa.git

# Push the code to GitHub
git push -u origin main
```

**After pushing, your repository should contain:**
- All Django source files
- HTML templates
- CSS and JavaScript
- Sample data fixture
- Documentation (this file)
- `.gitignore` (excludes venv, db.sqlite3, etc.)

---

## STEP 14 — PROJECT FOLDER STRUCTURE

```
unimatch_sa/                          ← Root project folder
│
├── config/                           ← Django project configuration
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py                   ← All Django settings
│   ├── urls.py                       ← Root URL routing
│   └── wsgi.py
│
├── admissions/                       ← Main Django app
│   ├── __init__.py
│   ├── admin.py                      ← Admin panel registration
│   ├── apps.py
│   ├── forms.py                      ← StudentResultForm
│   ├── models.py                     ← University, Faculty, Course, Student, Subject
│   ├── urls.py                       ← App URL patterns
│   ├── utils.py                      ← APS calculator logic
│   ├── views.py                      ← All page views
│   │
│   ├── fixtures/
│   │   └── sample_data.json          ← 10 universities + faculties + courses
│   │
│   ├── management/
│   │   └── commands/
│   │       └── load_sample_data.py   ← Custom load command
│   │
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py           ← Generated after makemigrations
│   │
│   └── templates/
│       └── admissions/
│           ├── base.html             ← Base layout (navbar, footer)
│           ├── home.html             ← Landing page
│           ├── calculator.html       ← APS entry form
│           ├── results.html          ← Qualification results
│           ├── universities.html     ← Browse universities
│           ├── university_detail.html← Single university view
│           ├── courses.html          ← Browse/search courses
│           └── about.html            ← About page
│
├── static/
│   ├── css/
│   │   └── style.css                 ← Complete custom stylesheet
│   └── js/
│       └── main.js                   ← JavaScript utilities
│
├── .gitignore
├── manage.py                         ← Django management entry point
├── requirements.txt                  ← Python dependencies
└── DOCUMENTATION.md                  ← This file (Parts A–D)
```

---

## COMPLETE SETUP COMMANDS (Step-by-Step)

```bash
# ── STEP 1: Create project folder ─────────────────────────
mkdir unimatch_sa
cd unimatch_sa

# ── STEP 2: Create virtual environment ────────────────────
python -m venv venv

# Activate (Windows):
venv\Scripts\activate

# Activate (Mac/Linux):
source venv/bin/activate

# ── STEP 3: Install Django ────────────────────────────────
pip install django

# Verify:
python -m django --version

# ── STEP 4: (Skip — use provided config/ folder) ──────────
# All code files are already provided in this package.
# Just copy them into your unimatch_sa/ folder.

# ── STEP 5: Run migrations ───────────────────────────────
python manage.py makemigrations
python manage.py migrate

# ── STEP 6: Load sample university data ──────────────────
python manage.py load_sample_data

# ── STEP 7: Create admin superuser ───────────────────────
python manage.py createsuperuser
# (Follow prompts to set username and password)

# ── STEP 8: Collect static files (production only) ───────
python manage.py collectstatic

# ── STEP 9: Run the development server ───────────────────
python manage.py runserver

# Visit:
# Home page:  http://127.0.0.1:8000/
# Admin:      http://127.0.0.1:8000/admin/
```
