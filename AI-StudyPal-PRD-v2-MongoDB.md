# Product Requirements Document (PRD)
## AI Study Pal: Intelligent Educational Study Assistant
### Bachelor's Capstone Project Edition

**Document Version:** 2.0  
**Last Updated:** December 2025  
**Project Owner:** Bachelor's Capstone Team  
**Status:** Bachelor College Student Project (Ready for Development)  
**Target Audience:** Undergraduate Students (College Level)

---

## Executive Summary

AI Study Pal is a web-based, AI-powered educational study assistant designed specifically for bachelor-level college students to optimize their learning outcomes through intelligent study planning, personalized content generation, and automated assessment. The platform leverages machine learning, deep learning, and natural language processing to create contextually-aware study aids including personalized study schedules, practice quizzes, content summarization, motivational feedback, and resource recommendations.

This project is a bachelor's capstone deliverable that comprehensively demonstrates mastery of:
- **Python Programming** (data processing, backend development)
- **Machine Learning** (logistic regression, K-means clustering, model evaluation)
- **Deep Learning** (Keras neural networks, GloVe embeddings, sequence modeling)
- **Natural Language Processing** (NLTK, tokenization, keyword extraction)
- **Web Development** (Flask, REST APIs, HTML/CSS/JavaScript)
- **Database Management** (MongoDB, data schema design, CRUD operations)
- **Data Science** (EDA, data cleaning, statistical analysis)

The platform targets college students across all academic disciplines, providing a streamlined, accessible interface requiring minimal technical knowledge while delivering sophisticated AI functionality for real educational value.

---

## 1. Product Overview

### 1.1 Vision Statement

To empower college students with an intelligent, AI-powered study companion that transforms how they prepare for exams, complete assignments, and master complex subjects through personalized learning guidance and adaptive study strategies.

### 1.2 Problem Statement

**College Student Pain Points:**
- College students struggle to create realistic, discipline-appropriate study plans that balance multiple courses
- Manual quiz creation for exam preparation is time-consuming and often misses key concepts
- Summarizing lengthy lecture notes and textbook chapters is cognitively demanding
- Generic study advice doesn't address subject-specific learning challenges
- Limited immediate feedback during self-directed study sessions
- Difficulty maintaining motivation during long exam preparation periods
- No structured way to organize and prioritize study materials across multiple courses

**Market Opportunity:**
College students represent a highly engaged demographic willing to adopt AI tools. Current EdTech solutions either oversimplify study planning (basic flashcard apps) or introduce excessive complexity (enterprise LMS systems). AI Study Pal fills this gap by delivering sophisticated, curriculum-aligned AI capabilities through an intuitive, purpose-built interface optimized for college students' workflow.

### 1.3 Success Metrics

**Engagement Metrics (College-Specific):**
- Study plan completion rate ≥ 75% (before exams/assignments)
- Quiz attempt completion rate ≥ 80% (once initiated)
- Average session duration ≥ 15 minutes (indicating deep engagement)
- Return user rate ≥ 65% (7-day, semester-based)
- Multi-course usage: ≥ 70% of users utilize for 2+ courses

**Quality Metrics:**
- Quiz relevance to curriculum ≥ 90% (verified against course materials)
- Summarization ROUGE-L score ≥ 0.65 (semantic content preservation)
- Study plan realism rating ≥ 4.3/5.0 (student survey)
- Study tips applicability ≥ 4.1/5.0 (subject-specific feedback)
- Feedback appropriateness ≥ 4.4/5.0 (motivational tone evaluation)

**Technical Performance Metrics:**
- Web app load time ≤ 2 seconds (90th percentile)
- Quiz generation latency ≤ 3 seconds
- Study plan generation latency ≤ 5 seconds
- Summary generation latency ≤ 4 seconds
- System uptime ≥ 99.5% (considering college semester calendars)

**Learning Outcome Metrics:**
- Quiz average score improvement ≥ 8% over repeat attempts
- Student reported confidence improvement ≥ 4.2/5.0 (post-study)
- Exam performance correlation study (future: track actual grade improvements)

---

## 2. Target Users & Personas (College Students)

### 2.1 Primary User Segments

**Segment 1: Exam Preparation Students**
- **Profile:** Undergraduates preparing for midterms, finals, standardized tests (GRE, GMAT prep)
- **Courses:** Engineering, Computer Science, Business, Medicine, Law
- **Goals:** Master complex topics, identify weak areas, achieve high grades, pass licensing exams
- **Pain Points:** Time pressure (multiple exams simultaneously), content volume, abstract concepts
- **Usage Pattern:** Intensive, deadline-driven (2-6 weeks before exams)

**Segment 2: Assignment & Project-Based Learners**
- **Profile:** Undergraduates working on coursework, projects, research papers throughout semester
- **Courses:** All disciplines
- **Goals:** Understand assignment requirements, grasp underlying concepts, complete work efficiently
- **Pain Points:** Understanding complex requirements, managing multiple deadlines, concept clarity
- **Usage Pattern:** Regular, ongoing throughout 15-week semester

**Segment 3: Struggling/At-Risk Students**
- **Profile:** Undergraduates facing academic challenges, retaking courses, needing concept reinforcement
- **Goals:** Improve grades, build confidence, catch up with peers, understand foundational concepts
- **Pain Points:** Confidence gaps, complex material, limited one-on-one help, time management
- **Usage Pattern:** Intensive, consistent engagement (entire semester)

**Segment 4: STEM-Focused Advanced Learners**
- **Profile:** Engineering, CS, Mathematics, Science majors pursuing challenging coursework
- **Goals:** Master advanced topics, solve complex problems, prepare for technical interviews
- **Pain Points:** Finding resources matching course rigor level, problem-solving practice, depth of content
- **Usage Pattern:** Sustained engagement (entire semester + summer for internship prep)

### 2.2 College Student Personas

**Persona 1: Aisha - The Engineering Major (Goal-Oriented Achiever)**
- Age: 20, Sophomore studying Mechanical Engineering
- GPA Target: 3.7+
- Courses: Thermodynamics, Fluid Mechanics, Calculus III, Materials Science
- Tech Comfort: High (uses GitHub, coding frequently)
- Study Style: Structured, deadline-driven, goal-oriented
- Key Needs:
  - Realistic time-bound plans for 4 simultaneous courses
  - Problem-solving focused quizzes (not just memorization)
  - Integration with college calendar (exam schedules, assignment due dates)
  - Difficulty-adaptive content (can handle advanced material)
  - Downloadable study schedules to share with study group

**Persona 2: Marcus - The Struggling Learner (Support-Seeking)**
- Age: 19, Freshman studying Business Administration
- GPA: Currently 2.5, wants to improve to 3.0+
- Courses: Accounting, Economics, Business Law, Marketing
- Tech Comfort: Medium (basic proficiency)
- Study Style: Needs structure, benefits from encouragement, learns best through practice
- Key Needs:
  - Simple, confidence-building plans (not overwhelming)
  - Beginner-friendly quizzes with detailed explanations
  - Encouragement and motivational feedback
  - Clear resource recommendations (where to get help)
  - Progress tracking to build confidence

**Persona 3: Priya - The STEM Powerhouse (Advanced Learner)**
- Age: 21, Junior studying Computer Science & Physics (double major)
- GPA: 3.8+, pursuing graduate school
- Courses: Data Structures, Quantum Mechanics, Advanced Algorithms, Discrete Math
- Tech Comfort: Very High (aspiring software engineer)
- Study Style: Self-directed, interested in cutting-edge content, challenges preferred
- Key Needs:
  - Advanced-level content and challenging quizzes
  - Research paper summarization for literature review
  - Integration with research projects and assignments
  - API access for potential custom integrations
  - Performance analytics and learning insights

**Persona 4: James - The Busy Commuter (Time-Constrained)**
- Age: 22, Senior studying Marketing, works part-time
- GPA: 3.2, balancing work and school
- Courses: Final courses before graduation
- Tech Comfort: Medium-High (uses mobile primarily)
- Study Style: Mobile-first, short focused sessions, efficiency-focused
- Key Needs:
  - Mobile-optimized interface (studies on bus commute)
  - Quick 10-15 minute study sessions
  - Offline access capability
  - Integration with calendar app and reminders
  - Progress sync across devices

---

## 3. Core Features & Functionality (Mapped to Course Curriculum)

### 3.1 Feature Overview & User Stories

This section maps each feature to AI/ML curriculum topics students learn in the course:

#### **Feature 1: AI-Generated Study Plans** (Curriculum: Python, Data Structures, Algorithms)

**Description:**  
System generates personalized, college-specific study schedules based on user inputs (course name, exam date, available study hours, difficulty level). Plans break down course content into daily learning objectives, accounting for college calendar (midterms, finals, holidays).

**Curriculum Alignment:**
- Python: Data structures for schedule representation
- Algorithms: Scheduling algorithms, optimization
- Data Science: Time allocation based on topic complexity

**User Stories:**

- **US-1.1:** As a college student with 3 courses and a midterm in 2 weeks, I want to generate a realistic study plan for Calculus that accounts for my other courses so that I can manage my time effectively without falling behind.
  - Acceptance Criteria:
    - Plan displays course breakdown into 4-6 core topics (e.g., limits, derivatives, integrals)
    - Daily time allocation accounts for other courses (15 hrs/week total max)
    - Includes exam date countdown
    - Prioritizes high-weight topics (first midterm question coverage)
    - Plan is downloadable as PDF/CSV compatible with Google Calendar

- **US-1.2:** As a senior taking advanced courses, I want to adjust study plan difficulty (Foundational/Standard/Advanced) so that I can customize content depth matching my current course level.
  - Acceptance Criteria:
    - Three difficulty levels available
    - Advanced level includes: proofs, theoretical foundations, extensions
    - Standard level: course lecture material coverage
    - Foundational level: prerequisite concept review
    - Time allocation adjusts by 20-40% per difficulty

- **US-1.3:** As a struggling student, I want to receive specific study tips for each topic (e.g., "Review derivatives before integration practice") so that I understand both what and how to study effectively.
  - Acceptance Criteria:
    - Each topic includes 2-3 discipline-specific study tips
    - Tips include: practice problems, visualization strategies, common mistakes
    - Tips reference textbook chapters and lecture numbers (if available)
    - Tips adapt to course discipline (STEM vs. humanities vs. business)

**Technical Implementation:**
- **Python Component:** 
  - Input validation: Course name, study hours (2-8), date range (7-90 days)
  - Data structures: Topic trees, schedule matrices
  - Algorithm: Topological sorting for topic prerequisites
- **Machine Learning Component:**
  - K-means clustering (scikit-learn) to group related topics
  - Regression model to estimate topic complexity/time
  - Feature engineering: topic interdependency, course difficulty level
- **Output:** Structured JSON plan, downloadable CSV with Google Calendar integration

**Dependencies:**
- Educational content database (college curriculum data, textbook chapter mappings)
- NLP preprocessing pipeline for course content parsing
- Pandas, NumPy for data structuring and time calculations

---

#### **Feature 2: Automated Quiz System** (Curriculum: Machine Learning, Classification)

**Description:**  
System generates subject-specific, difficulty-graded multiple-choice quizzes (5-10 questions) from lecture notes, textbook excerpts, or selected topics. Uses logistic regression to classify question difficulty (Easy/Medium/Hard for college level).

**Curriculum Alignment:**
- Machine Learning: Logistic regression, classification, feature extraction
- NLP: Text processing, feature engineering (Bag-of-Words)
- Statistical Testing: Model evaluation (accuracy, precision, recall, F1-score)

**User Stories:**

- **US-2.1:** As a student preparing for my Organic Chemistry exam, I want to generate a 8-question quiz on "Reaction Mechanisms" from my lecture notes so that I can identify knowledge gaps before the actual exam.
  - Acceptance Criteria:
    - Quiz generates in ≤ 3 seconds
    - Questions span 80%+ of topic concepts from input material
    - Each question has 4 distinct options (including plausible distractors)
    - Questions include: definitional, conceptual application, problem-solving
    - Quiz difficulty indicated (Easy/Medium/Hard)

- **US-2.2:** As a freshman in Calculus I, I want beginner-focused quizzes with detailed explanations so that I can learn from mistakes without feeling frustrated.
  - Acceptance Criteria:
    - Easy quizzes (60%): Direct definitions, straightforward calculations, concept recall
    - Medium quizzes (30%): Application problems, multi-step thinking
    - Hard quizzes (10% for challenge): Proof-based, complex problem-solving
    - Each answer includes: explanation, relevant formula/theorem, related concept link

- **US-2.3:** As a student retaking a course, I want to track my quiz performance and see improvement over time so that I can monitor my progress and identify persistent weak areas.
  - Acceptance Criteria:
    - Quiz scores recorded with timestamp and question details
    - Performance dashboard shows: quiz history, average scores, improvement trends
    - Weak topic identification (topics with <70% accuracy)
    - Recommended review topics based on performance

**Technical Implementation:**
- **Machine Learning (Curriculum Core):**
  - Model: Logistic Regression (scikit-learn)
  - Training: 1,000+ labeled educational questions with difficulty ratings
  - Features: Bag-of-Words (TF-IDF), question length, syntax complexity
  - Model Evaluation: Accuracy ≥ 85%, F1-score per difficulty level
  - Hyperparameter Tuning: Cross-validation, regularization (L2)
  
- **Question Generation Pipeline:**
  - Text preprocessing: Tokenization, stopword removal, stemming (NLTK)
  - Keyword extraction: TF-IDF ranking, phrase extraction
  - Template-based generation: 15+ question templates
  - Distractor generation: Wrong but plausible answer options
  
- **Output:** JSON quiz with questions, options, correct answer, explanation, difficulty label

**Dependencies:**
- scikit-learn for logistic regression model
- NLTK for NLP processing (tokenization, POS tagging)
- Pre-labeled question difficulty dataset (created from educational datasets)
- Question template library (discipline-specific: STEM, Business, Humanities)

---

#### **Feature 3: Intelligent Text Summarization** (Curriculum: Deep Learning, NLP)

**Description:**  
System automatically summarizes long-form educational text (lecture notes, textbook chapters, research papers) from 500-3000 words to 100-500 words while preserving key concepts. Uses neural networks with GloVe embeddings.

**Curriculum Alignment:**
- Deep Learning: Keras neural networks, embedding layers, sequence models
- NLP: Word embeddings (GloVe), sentence tokenization, semantic similarity
- Evaluation Metrics: ROUGE score (Recall-Oriented Understudy for Gisting Evaluation)

**User Stories:**

- **US-3.1:** As a busy college student, I want to paste my 10-page lecture notes and get a 1-page summary so that I can review key concepts quickly without re-reading everything before the exam.
  - Acceptance Criteria:
    - Accepts text paste (max 50KB) and file uploads (PDF, DOCX, TXT)
    - Generates summary at user-selected compression: 20%, 30%, 50%
    - Summary preserves ≥ 75% semantic content (ROUGE-L score ≥ 0.70)
    - Summary is grammatically correct and coherent
    - Processing time ≤ 4 seconds

- **US-3.2:** As a graduate-school-preparing senior, I want to summarize research papers for my literature review so that I can quickly understand each paper's contribution and findings.
  - Acceptance Criteria:
    - Supports academic paper summarization (abstracts, introduction, conclusion)
    - Maintains technical terminology and key findings accuracy
    - Produces 150-500 word summaries from papers
    - Option to highlight key findings/citations

- **US-3.3:** As a student with dyslexia, I want to summarize textbook chapters into shorter, more manageable pieces so that I can study more effectively.
  - Acceptance Criteria:
    - Adjustable summary length (short/medium/long)
    - Large, readable font option in output
    - Plain language option (reduce jargon)
    - Audio playback of summary

**Technical Implementation:**
- **Deep Learning Model (Curriculum Core):**
  - Architecture: Sequence-to-sequence (encoder-decoder) in Keras
  - Encoder: Bidirectional LSTM, input embedding using GloVe (100-dim)
  - Decoder: LSTM with attention mechanism (optional for stretch goal)
  - Training: 5,000+ paired text/summary examples
  - Loss function: Categorical cross-entropy
  - Optimizer: Adam
  
- **Preprocessing:**
  - Sentence tokenization (NLTK sent_tokenize)
  - Word tokenization with vocabulary filtering
  - Padding sequences for uniform input size
  - GloVe embedding lookup (pre-trained 100-dimensional vectors)
  
- **Evaluation:**
  - ROUGE-1, ROUGE-2, ROUGE-L scores on test set
  - Human evaluation: 20 samples manually reviewed for quality
  - Fallback: Extractive summarization (sentence ranking by importance)
  
- **Output:** Plain text summary with word count, readability metrics

**Dependencies:**
- Keras/TensorFlow for DL model
- Pre-trained GloVe embeddings (100-dim, available online)
- NLTK for sentence/word tokenization
- Training dataset: CNN/DailyMail dataset or educational text pairs
- ROUGE library for automatic evaluation

---

#### **Feature 4: AI Motivational Feedback Generator** (Curriculum: NLP, Text Generation)

**Description:**  
System generates personalized, contextually appropriate encouraging feedback based on user performance (quiz scores, completion milestones) and subject. Feedback is supportive, believable, and optimized for college students.

**Curriculum Alignment:**
- NLP: Template-based text generation, semantic similarity
- Sentiment Analysis: Understanding emotional tone
- Personalization: Context-aware content generation

**User Stories:**

- **US-4.1:** As a struggling student, I want encouraging feedback after completing a difficult quiz so that I feel motivated to continue studying rather than giving up.
  - Acceptance Criteria:
    - Feedback automatically generated based on quiz score and subject
    - Score 70%+: Positive reinforcement with next learning steps (e.g., "Great work on momentum! Next, tackle energy conservation.")
    - Score 40-70%: Growth-oriented with specific weak areas (e.g., "You're getting Newton's laws! Focus on application problems next.")
    - Score <40%: Empathetic with encouragement to retry (e.g., "Thermodynamics is challenging! Review the first law, then try again.")
    - Feedback personalized to subject (e.g., "You're mastering organic chemistry reactions!")
    - Tone is warm, encouraging, never condescending

- **US-4.2:** As a high-performing student, I want challenging feedback that acknowledges my progress and suggests advanced topics so that I stay engaged with the material.
  - Acceptance Criteria:
    - High-score feedback (90%+) includes praise and challenge
    - Suggests related advanced topics or applications
    - Encourages deeper exploration (proofs, extensions)
    - Maintains motivational tone while elevating expectations

- **US-4.3:** As a student planning my semester, I want milestone feedback (e.g., "You've completed 50% of your study plan!") so that I stay motivated and see progress.
  - Acceptance Criteria:
    - Milestone messages at 25%, 50%, 75%, 100% completion
    - Personalized to study goal (exam prep, assignment completion)
    - Includes motivational message + celebration emoji/visual

**Technical Implementation:**
- **NLP Component:**
  - Template library: 50+ feedback templates organized by:
    - Score range (0-30%, 30-60%, 60-90%, 90-100%)
    - Emotional tone (empathetic, encouraging, challenging)
    - Subject discipline (STEM, Business, Humanities, etc.)
  - Subject injection: Templates incorporate actual subject/topic name
  - Randomization: Multiple templates per score range to avoid repetition
  
- **Text Generation:**
  - Rule-based generation with parameter substitution
  - GloVe embedding-based similarity checking (ensure feedback relevance)
  - Fallback to rule-based generation (if neural model insufficient)
  
- **Output:** Plain text feedback string (1-3 sentences), optional emoji/visual

**Dependencies:**
- Pre-trained GloVe embeddings for similarity checking
- NLTK for text processing and validation
- Feedback template library (JSON, organized by score/subject)
- Sentiment analysis (optional: verify tone before output)

---

#### **Feature 5: Resource Suggestion System** (Curriculum: Machine Learning, K-means Clustering)

**Description:**  
System recommends curated study resources (textbooks, videos, practice problems, online tutorials, study guides) specific to user's subject and struggling topics. Uses K-means clustering to organize topics and match resources.

**Curriculum Alignment:**
- Machine Learning: K-means clustering, similarity metrics, ranking
- Information Retrieval: TF-IDF, cosine similarity
- Recommendation Systems: Collaborative filtering (future enhancement)

**User Stories:**

- **US-5.1:** As a student struggling with Calculus limits, I want resource recommendations including Khan Academy videos, practice problem sets, and visual explanations so that I can find the learning style that works best for me.
  - Acceptance Criteria:
    - System recommends 4-6 resources per topic
    - Resource types mixed: video tutorials, articles, practice problems, interactive tools
    - Each resource includes: title, brief description (2-3 sentences), link, difficulty level, estimated time
    - Resources ranked by relevance to specific topic/course level
    - Links verified and working (quarterly verification)

- **US-5.2:** As a senior preparing for graduate school entrance exams, I want advanced resource recommendations including research papers and theoretical topics so that I can go deeper than undergraduate material.
  - Acceptance Criteria:
    - Advanced-level resources available (proofs, extensions, research)
    - Option to filter by resource type (video, paper, interactive, textbook)
    - Resources include citations and author credentials
    - Difficulty level clearly indicated

- **US-5.3:** As a student with limited internet access, I want resources that include downloadable PDFs and offline-accessible materials so that I can study without constant connectivity.
  - Acceptance Criteria:
    - Flag resources available as offline (PDF download, cached)
    - Provide download links where legally available
    - Include open educational resources (OER) priority

**Technical Implementation:**
- **Machine Learning (K-means Clustering):**
  - Algorithm: K-means clustering (scikit-learn)
  - Feature input: Cleaned educational content, topic metadata
  - Clustering: Group similar topics into K clusters (K=50-100 for breadth)
  - Topic assignment: Classify user query to nearest cluster
  
- **Resource Matching:**
  - Resource database: 500+ topics with 3-6 curated resources each
  - Scoring: TF-IDF similarity between query and resource metadata
  - Ranking: Combine similarity score + quality score + user ratings
  - Output: Top 4-6 resources sorted by relevance
  
- **Data Structure:**
  - Topics: topic_id, topic_name, related_topics, difficulty_level
  - Resources: resource_id, url, title, description, type, subject, difficulty, rating
  - Topic-Resource mapping: topic_id → [resource_ids]

**Dependencies:**
- scikit-learn for K-means clustering and TF-IDF
- Resource database (CSV/JSON) with 500+ curated resources
- Topic ontology/taxonomy (from educational curricula)
- Periodic resource link verification (automated crawler)

---

#### **Feature 6: Study Schedule Download & Calendar Integration** (Curriculum: Data Management, File I/O)

**Description:**  
Users can download generated study plans in multiple formats (CSV, PDF, ICS calendar) for offline access, printing, or integration with college calendar systems (Google Calendar, Outlook).

**Curriculum Alignment:**
- Data Management: File formats, data export
- Web Development: File serving, MIME types
- Integration: Calendar protocols (ICS/iCal), API integration

**User Stories:**

- **US-6.1:** As a student, I want to download my study plan as a printable PDF so that I can hang it on my wall and track progress with a physical checklist.
  - Acceptance Criteria:
    - PDF includes: weekly overview, daily breakdown, topic descriptions, tips
    - Formatted for printing (A4/Letter, readable font sizes)
    - Includes checkbox areas for daily completion tracking
    - Header includes: course name, exam date, personalization (student name)
    - File named: "Study-Plan-[Course]-[Date].pdf"

- **US-6.2:** As a student using Google Calendar, I want to import my study plan so that my study sessions appear alongside classes and assignments in my calendar.
  - Acceptance Criteria:
    - ICS (iCalendar) format supported for universal calendar import
    - Each study session creates calendar event: date, time, duration, topic
    - Event description includes: learning objectives, tips, resource links
    - Color-coded by course/subject
    - Import instructions provided in app

- **US-6.3:** As a data-organized student, I want to download my study plan as CSV so that I can import it into my spreadsheet system or other study tracking tools.
  - Acceptance Criteria:
    - CSV includes columns: Date, Day, Topic, Duration (hours), Tips, Resources
    - Compatible with Excel, Google Sheets, and common spreadsheet apps
    - Proper encoding for special characters
    - File named: "Study-Plan-[Course]-[Date].csv"

**Technical Implementation:**
- **CSV Generation (Python):**
  - Use Pandas DataFrame to structure plan data
  - Export to CSV with proper encoding (UTF-8)
  - Handle special characters, quotes properly
  
- **PDF Generation (Python):**
  - Use ReportLab or weasyprint library
  - Custom template with HTML/CSS styling
  - Include: course name, plan timeline, topics, tips, progress tracking
  - Support A4 and Letter paper sizes
  
- **ICS Calendar Generation (Python):**
  - Use icalendar library
  - Create VEVENT for each study session
  - Include: DTSTART, DTEND, SUMMARY, DESCRIPTION, LOCATION (if applicable)
  - Support recurring events for weekly topics
  
- **Output:** Files generated on-demand, served via Flask with correct MIME types

**Dependencies:**
- Pandas for data structuring
- ReportLab or weasyprint for PDF generation
- icalendar library for calendar format
- Flask file serving (send_file)

---

### 3.2 Feature Priority & Implementation Order

| Feature | Priority | ML/DL Component | Complexity | User Impact | MVP | Phase 2 |
|---------|----------|-----------------|-----------|-------------|-----|---------|
| Study Plans | P0 | K-means clustering | High | Very High | ✓ | — |
| Quiz Generation | P0 | Logistic Regression | High | Very High | ✓ | — |
| Text Summarization | P0 | Keras Neural Network + GloVe | High | High | ✓ | — |
| Feedback Generator | P1 | NLP Template-based | Medium | High | ✓ | — |
| Resource Suggestions | P1 | K-means + TF-IDF | Medium | Medium | ✓ | — |
| Schedule Download | P1 | Data Export (no ML) | Low | Medium | ✓ | — |
| Performance Tracking | P2 | Data Analytics | Medium | Medium | — | ✓ |
| Adaptive Difficulty | P2 | Collaborative Filtering | High | Medium | — | ✓ |
| Mobile App | P3 | Mobile Framework | Very High | High | — | ✓ |

---

## 4. User Experience & Interface Requirements

### 4.1 College Student User Journey

**Journey 1: New User - Midterm Exam Preparation**

1. **Sign-up/Login:** Student lands on homepage, signs up with college email (student@college.edu)
2. **Onboarding Tutorial:** 2-minute interactive walkthrough of key features
3. **Study Plan Creation:** 
   - Input: Course name (with autocomplete from 500+ college courses)
   - Input: Midterm date (from college calendar or manual entry)
   - Input: Study hours available (2-8 hours/week)
   - Input: Current knowledge level (never studied, some background, strong foundation)
   - System generates 2-week plan with 4-6 core topics
4. **Plan Review & Customization:**
   - View plan timeline: daily topics, time allocation, tips
   - Option to adjust difficulty level
   - Download as PDF/CSV/ICS
   - Share plan link with study group
5. **Quiz Generation:**
   - Select topic from plan (e.g., "Limits and Continuity")
   - Choose quiz difficulty (Easy/Medium for freshman, Medium/Hard for senior)
   - Generate 8-question quiz
   - Take quiz, receive immediate feedback
   - Review answers with explanations
6. **Feedback & Encouragement:**
   - Receive personalized feedback based on quiz score
   - See progress visualization (quiz scores over time)
   - Get resource recommendations for weak areas
7. **Ongoing Use:**
   - Return weekly to track progress
   - Generate new quizzes for different topics
   - Adjust study plan if pace differs from expectations
   - Download updated plan periodically

**Journey 2: Returning User - Regular Course Management**

1. **Login:** Student logs in (password or college SSO integration - future)
2. **Dashboard:**
   - View active study plans (current semester)
   - See recent quiz scores and trends
   - Quick stats: topics completed, quiz performance by topic
   - Upcoming exam/assignment deadlines
3. **Weekly Usage:**
   - Select course from plan
   - Generate quiz for this week's topic
   - Complete quiz, review explanations
   - Summarize lecture notes from this week
   - Review recommended resources for weak areas
   - Mark topics complete in plan
4. **Feedback Loop:**
   - Receive motivational messages on completion milestones (25%, 50%, 75%, 100%)
   - See improvement trends in quiz scores
   - Get recommendations for advanced topics if performing well

---

### 4.2 Interface Layout & Pages

**Page 1: Landing Page**
- Hero Section:
  - Headline: "Ace Your College Courses with AI-Powered Study Plans"
  - Subheading: "Study smarter, not harder. Personalized for your college classes."
  - CTA Button: "Create Your First Study Plan" (prominent, contrasting color)
  - Value Prop: "2-minute setup, lifetime access to personalized study guides"
  
- Features Overview:
  - Feature cards (4): Study Plans, Smart Quizzes, Lecture Summarization, Motivation
  - Each with icon, 1-line description, benefit statement
  
- Social Proof:
  - Student testimonials (3-4): Quotes from real students, college/major/GPA
  - Stats: "1,000+ students, 50+ colleges, 4.8/5 rating"
  
- Sign-up/Login Section:
  - Email signup with college email recommendation
  - Google Sign-In (for convenience)
  - Link to login for existing users

**Page 2: Study Plan Generator**
- Multi-Step Form:
  - Step 1: Course Selection
    - Input: Course name (searchable dropdown of 500+ courses) OR custom name
    - Suggestion: "Common courses: Calculus I, Chemistry I, Biology II, etc."
    
  - Step 2: Exam/Deadline Details
    - Exam/Assignment date (calendar picker)
    - Study duration: Calculate weeks remaining
    - Time available: Slider 1-8 hours/week
    - Display warning if insufficient time for topic coverage
    
  - Step 3: Difficulty Level
    - Radio buttons: Foundational, Standard, Advanced
    - Description of each (e.g., "Foundational: Review prerequisites")
    - Default: "Standard" for first attempt
    
  - Step 4: Review & Customize
    - Display generated plan: weekly breakdown, topics, tips
    - Allow: add/remove topics, adjust time allocation
    - Option to regenerate if unsatisfied

- Results Display:
  - Plan Timeline Visualization:
    - Gantt chart or calendar view showing daily topics/time
    - Expandable topic cards: Description, tips (2-3), key concepts
    - Difficulty indicator per topic (color-coded)
    
  - Action Buttons:
    - "Download PDF" (for printing)
    - "Download CSV" (for spreadsheet)
    - "Add to Calendar" (ICS download)
    - "Share with Study Group" (generates shareable link)
    - "Start Quiz on [First Topic]" (prominent button)

**Page 3: Quiz Interface**
- Quiz Header:
  - Course, topic, difficulty level, question count (e.g., "Calculus I > Limits & Continuity | Medium | 8 Questions")
  - Progress bar showing current question number
  - Optional timer (if desired by student)
  
- Question Display:
  - Question text (clear, properly formatted)
  - 4 multiple-choice options (A, B, C, D)
  - For math/science: LaTeX rendering for equations
  - Responsive design for long options
  
- Navigation:
  - "Previous" / "Next" buttons
  - "Mark for Review" button (highlights question for later review)
  - Question number selector (jump to any question)
  - "Finish Quiz" button when all answered
  
- Results Page:
  - Score display: "You scored 7/8 (87.5%)"
  - Performance feedback: Personalized message based on score
  - Topic-wise breakdown: "Limits: 100%, Continuity: 67%"
  - Weak areas highlighted: "Review continuity concepts"
  
- Answer Review:
  - For each question: question, your answer, correct answer, explanation
  - Links to resources for topics you struggled with
  - Option to "Retake Quiz" or "Try Another Topic"

**Page 4: Text Summarization Tool**
- Input Section:
  - Textarea: "Paste your lecture notes, textbook section, or article"
  - File upload: Drag-drop or browse (PDF, DOCX, TXT, up to 50MB)
  - OR: Paste from URL (future feature)
  
- Configuration:
  - Compression level slider: 20%, 30%, 50%
  - Checkbox: "Academic paper format" (for research papers)
  - Checkbox: "Plain language" (reduce jargon)
  - Button: "Summarize" (prominent)
  - Progress indicator during processing (≤4 seconds)
  
- Output Section:
  - Original text (collapsed, word count shown)
  - Summary (displayed, word count shown)
  - Copy button ("Copy Summary to Clipboard")
  - Download button ("Download Summary as PDF")
  - Share button ("Share Summary link")
  - Option to "Adjust Compression" and regenerate

**Page 5: Dashboard (Post-Login)**
- Top Section: Quick Stats
  - Cards displaying: Active plans, total quizzes taken, quiz avg score, hours studied
  
- Active Plans Section:
  - List of in-progress plans with progress bar (% complete)
  - For each: Course name, exam date, progress, "Continue" button
  - Option to "Create New Plan"
  
- Recent Activity:
  - Latest quiz scores (topic, score, date)
  - Summarization history (file, date)
  - Milestone celebrations if applicable
  
- Recommended Next Steps:
  - "Your next topic: [Topic Name]. Ready for a quiz?"
  - "You scored 65% on [Topic]. Review resources below."
  - Recommended resources based on performance
  
- Sidebar/Navigation:
  - My Plans, Quiz History, Study Progress, Settings, Logout

---

### 4.3 Design Principles (College-Optimized)

- **Clarity:** Clear hierarchy, minimal jargon, explicit instructions
- **Accessibility:** WCAG 2.1 AA minimum, keyboard navigation, screen reader support
- **Mobile-First:** Responsive design for phones (on-the-go studying)
- **Trust:** Privacy promise, transparent data use, clear academic integrity guidelines
- **Motivation:** Progress visualization, celebration moments, encouragement
- **Efficiency:** Minimal clicks to desired action, quick quiz/summary generation
- **Academic Integrity:** Clear disclaimer about use (supplementary learning, not exam cheating)

---

## 5. Technical Architecture & MongoDB Database

### 5.1 System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend Layer (React/Next.js)               │
│  (Landing, Plan Generator, Quiz, Summarizer, Dashboard UI)     │
└────────────┬────────────────────────────────────────┬───────────┘
             │                                        │
             ▼                                        ▼
┌─────────────────────────────────┐    ┌──────────────────────────┐
│   Flask REST API Backend        │    │  Authentication Service  │
│  (API routes for all features)  │    │  (JWT, college SSO)      │
└────────────┬────────────────────┘    └──────────────────────────┘
             │
    ┌────────┼────────┬─────────────┬─────────────┐
    │        │        │             │             │
    ▼        ▼        ▼             ▼             ▼
┌────────┐┌────────┐┌─────────┐ ┌────────┐ ┌──────────┐
│  ML    ││  DL    ││  NLP    │ │Data    │ │Resource  │
│Module  ││Module  ││Pipeline │ │Module  │ │Database  │
│(Logistic││(Keras)││(NLTK)   │ │(Pandas)│ │(Curated) │
│Regr.)  ││       ││        │ │       │ │          │
└────────┘└────────┘└─────────┘ └────────┘ └──────────┘
    │        │        │             │             │
    └────────┴────────┴─────────────┴─────────────┘
             │
             ▼
    ┌─────────────────────────────────────┐
    │   MongoDB Database (Collections)     │
    │  • users                            │
    │  • courses                          │
    │  • study_plans                      │
    │  • quizzes                          │
    │  • quiz_attempts                    │
    │  • topics                           │
    │  • resources                        │
    │  • feedback_templates               │
    │  • summarizations                   │
    │  • user_progress                    │
    └─────────────────────────────────────┘
             │
             ▼
    ┌─────────────────────────────────────┐
    │   Data & ML Artifacts               │
    │  • Trained models (sklearn/Keras)   │
    │  • GloVe embeddings (100-dim)       │
    │  • Topic taxonomy                   │
    │  • Resource curated list            │
    │  • Feedback template library        │
    └─────────────────────────────────────┘
```

### 5.2 Technology Stack (Complete)

**Frontend:**
- Framework: **React.js** or **Next.js** (SSR support for college accessibility)
- Styling: **Tailwind CSS** or **Material-UI**
- State Management: **Redux** or **Zustand**
- HTTP Client: **Axios** with interceptors for auth
- Form Handling: **React Hook Form** (efficient form management)
- Visualization: **Chart.js** or **Plotly.js** (progress tracking, performance graphs)
- Accessibility: **Axe DevTools**, **Wave** for testing

**Backend:**
- Framework: **Flask** (Python 3.9+)
- API Documentation: **Swagger/OpenAPI** (auto-generated from code)
- Authentication: **JWT (PyJWT)** with college email verification
- Input Validation: **Marshmallow** or **Pydantic**
- Rate Limiting: **Flask-Limiter** (prevent abuse)
- CORS: **Flask-CORS** (for frontend domain)
- Background Tasks: **Celery** + **Redis** (for async processing: PDF gen, email)

**Database - MongoDB (Core Requirement):**
- **MongoDB Atlas** (cloud, auto-scaling) OR local MongoDB instance
- **PyMongo** (Python driver) for backend connection
- **Mongoose** (optional: schema validation layer)
- **Collections:** (See Section 5.3 Data Schema below)
- **Indexing Strategy:** Indexes on frequently queried fields (user_id, course_id, exam_date)
- **Backup:** Automated daily snapshots (MongoDB Atlas feature)

**Machine Learning & Data:**
- Data Processing: **Pandas**, **NumPy**, **SciPy**
- ML Models: **scikit-learn** (logistic regression, K-means, TF-IDF)
- Deep Learning: **Keras/TensorFlow** (neural networks for summarization)
- NLP: **NLTK**, **SpaCy** (tokenization, keyword extraction, similarity)
- Embeddings: **GloVe** pre-trained 100-dimensional vectors (downloaded locally)
- Model Persistence: **joblib** or **pickle** (save trained models)
- Evaluation: **scikit-learn metrics** (accuracy, F1-score, ROUGE library)
- Visualization: **Matplotlib**, **Seaborn** (EDA during development)

**Supporting Libraries:**
- File Handling: **ReportLab** or **weasyprint** (PDF generation)
- Calendar: **icalendar** (ICS format for calendar integration)
- Email: **Flask-Mail** with **Sendgrid** (email notifications)
- Logging: **Python logging** module + **Sentry** (error tracking)
- Testing: **pytest**, **pytest-cov** (unit & integration tests)
- Code Quality: **flake8**, **black** (linting, formatting)

**Deployment & DevOps:**
- Containerization: **Docker** + **Docker Compose** (local dev & production)
- Deployment Platform: **Heroku** (easy college deployment) OR **AWS EC2 + RDS** (more control)
- CI/CD: **GitHub Actions** (automated testing, deployment)
- Monitoring: **Sentry** (error tracking), **LogRocket** (frontend monitoring)
- Database Monitoring: **MongoDB Atlas dashboard** (built-in monitoring)
- Analytics: **Google Analytics** (user behavior tracking)

**Development Environment:**
- Language: **Python 3.9+** (core backend)
- Virtual Env: **venv** or **Poetry** (dependency management)
- Package Manager: **pip** with **requirements.txt**
- Jupyter: **Jupyter Notebook** (for ML model exploration & EDA)
- Version Control: **Git** + **GitHub**
- IDE: **VSCode** with Python extension (recommended for students)

---

### 5.3 MongoDB Database Schema Design

**Collection 1: `users`**
```json
{
  "_id": ObjectId,
  "email": "student@college.edu",
  "college_email": "student@university.edu",
  "password_hash": "bcrypt_hash",
  "full_name": "John Doe",
  "college_name": "Stanford University",
  "major": "Computer Science",
  "year": "Junior",
  "gpa": 3.8,
  "profile_created_at": ISODate,
  "last_login": ISODate,
  "preferences": {
    "difficulty_default": "Standard",
    "study_hours_per_week": 8,
    "preferred_resource_type": ["videos", "practice_problems"],
    "timezone": "America/Los_Angeles"
  },
  "privacy": {
    "data_collection_consented": true,
    "share_progress_with_peers": false
  }
}
```

**Collection 2: `courses`**
```json
{
  "_id": ObjectId,
  "course_code": "CS101",
  "course_name": "Introduction to Computer Science",
  "college": "Stanford University",
  "discipline": "STEM",
  "difficulty_level": "Introductory",
  "credit_hours": 3,
  "typical_topics": ["Variables", "Control Flow", "Functions", ...],
  "textbook_references": [{"title": "...", "isbn": "..."}],
  "prerequisite_courses": ["CS100"],
  "created_at": ISODate,
  "is_active": true
}
```

**Collection 3: `study_plans`**
```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "course_id": ObjectId,
  "course_name": "Calculus I",
  "exam_date": ISODate,
  "created_at": ISODate,
  "start_date": ISODate,
  "plan_duration_weeks": 3,
  "difficulty_level": "Standard",
  "available_hours_per_week": 6,
  "topics": [
    {
      "topic_id": ObjectId,
      "topic_name": "Limits",
      "week": 1,
      "days": [1, 2],
      "hours_allocated": 2,
      "study_tips": ["Review the epsilon-delta definition", ...],
      "key_concepts": ["Limit definition", "Continuity", "Theorems"],
      "status": "not_started" // or "in_progress", "completed"
    },
    // ... more topics
  ],
  "total_topics": 6,
  "completion_percentage": 33,
  "status": "active" // or "completed", "archived",
  "notes": "Focus on derivatives before exam"
}
```

**Collection 4: `quizzes`**
```json
{
  "_id": ObjectId,
  "course_id": ObjectId,
  "topic_id": ObjectId,
  "topic_name": "Limits",
  "difficulty": "Medium",
  "num_questions": 8,
  "questions": [
    {
      "question_id": ObjectId,
      "question_text": "What is the limit of f(x) = x^2 as x approaches 2?",
      "question_type": "multiple_choice",
      "difficulty_score": 0.6,  // ML classification score
      "options": [
        {"label": "A", "text": "2", "is_correct": false},
        {"label": "B", "text": "4", "is_correct": true},
        // ... more options
      ],
      "correct_answer": "B",
      "explanation": "By direct substitution, (2)^2 = 4",
      "topic_keyword": "Direct Substitution"
    },
    // ... more questions
  ],
  "created_at": ISODate,
  "created_by": "system"  // or user_id if user-generated
}
```

**Collection 5: `quiz_attempts`**
```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "quiz_id": ObjectId,
  "course_id": ObjectId,
  "topic_name": "Limits",
  "attempt_number": 1,
  "started_at": ISODate,
  "completed_at": ISODate,
  "time_spent_seconds": 1200,
  "answers": [
    {
      "question_id": ObjectId,
      "user_answer": "B",
      "correct_answer": "B",
      "is_correct": true,
      "time_spent_seconds": 45
    },
    // ... more answers
  ],
  "score": 7,
  "total_questions": 8,
  "percentage": 87.5,
  "feedback": "Great work! You're mastering limits. Next, focus on continuity.",
  "weak_topics": ["Continuity"]
}
```

**Collection 6: `topics`**
```json
{
  "_id": ObjectId,
  "course_id": ObjectId,
  "topic_name": "Limits and Continuity",
  "subject_discipline": "Mathematics",
  "difficulty_level": "Introductory",
  "prerequisites": ["Basic Algebra"],
  "learning_objectives": [
    "Define limit formally (epsilon-delta)",
    "Calculate limits algebraically",
    "Understand continuity",
    // ... more objectives
  ],
  "estimated_hours": 4,
  "key_concepts": ["Limit", "Continuity", "Divergence"],
  "common_misconceptions": [
    "Confusing limit with function value",
    "Incorrectly applying limit laws"
  ],
  "study_tips": [
    "Visualize limits graphically before formal definition",
    "Practice epsilon-delta problems incrementally"
  ],
  "resources": [ObjectIds of resource documents],
  "related_topics": [ObjectId, ObjectId]
}
```

**Collection 7: `resources`**
```json
{
  "_id": ObjectId,
  "title": "Limits and Continuity - Khan Academy",
  "url": "https://www.khanacademy.org/math/calculus-1/limits",
  "resource_type": "video",  // video, article, practice_problems, textbook, interactive
  "subject": "Calculus",
  "related_topics": [ObjectId, ObjectId],
  "difficulty_level": "Introductory",
  "estimated_time_minutes": 45,
  "quality_rating": 4.7,  // out of 5, from user ratings
  "num_ratings": 123,
  "source": "Khan Academy",
  "source_authority": "high",
  "description": "Free video series on limits and continuity",
  "is_free": true,
  "language": "English",
  "accessibility_notes": "Closed captions available",
  "last_verified": ISODate,
  "url_valid": true
}
```

**Collection 8: `summarizations`**
```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "created_at": ISODate,
  "original_text": "Long lecture notes...",
  "original_word_count": 2500,
  "compression_level": 0.3,  // 20%, 30%, 50%
  "summary_text": "Concise summary...",
  "summary_word_count": 750,
  "processing_time_seconds": 2.3,
  "model_version": "v1.0",
  "quality_metrics": {
    "rouge_1": 0.68,
    "rouge_2": 0.55,
    "rouge_l": 0.72
  },
  "readability_score": 8.2,  // Flesch Kincaid Grade
  "file_type": "pdf"  // or txt, docx,
}
```

**Collection 9: `feedback_templates`**
```json
{
  "_id": ObjectId,
  "score_range_min": 70,
  "score_range_max": 89,
  "emotional_tone": "encouraging",
  "discipline": "STEM",
  "templates": [
    "Great work on {subject}! You're getting the hang of {topic_noun}. Next, tackle {next_topic}.",
    "You're doing well with {subject}! {suggestion}.",
    // ... more templates
  ]
}
```

**Collection 10: `user_progress`**
```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "course_id": ObjectId,
  "total_quizzes_attempted": 15,
  "total_quiz_score": 1305,  // sum of all scores
  "average_quiz_score": 87,
  "topics_completed": 4,
  "topics_total": 6,
  "topic_scores": {
    "Limits": {"attempts": 3, "average": 82},
    "Derivatives": {"attempts": 4, "average": 91},
    "Integrals": {"attempts": 2, "average": 78}
  },
  "last_quiz_attempt": ISODate,
  "study_streak_days": 7,
  "total_study_hours": 18,
  "improvement_percentage": 12,  // vs. first quiz
  "estimated_exam_readiness": 0.73  // 0-1 scale
}
```

### 5.4 Data Flow for Core Features

**Study Plan Generation Data Flow:**
```
User Input (Course, Exam Date, Hours/Week)
    ↓
Input Validation (MongoDB: verify course exists)
    ↓
Topic Decomposition 
    ├─ Fetch topics from MongoDB.topics
    ├─ K-means Clustering (scikit-learn) to group related topics
    ├─ Rank by importance & prerequisites
    └─ Generate time allocations (rule-based algorithm)
    ↓
Study Tips Generation (NLTK keyword extraction from topics)
    ↓
Create Study Plan Document (JSON structure)
    ↓
Insert into MongoDB.study_plans
    ↓
Return plan to frontend (JSON)
    ↓
Frontend renders plan timeline, user can download
```

**Quiz Generation Data Flow:**
```
User Input (Course, Topic, Difficulty Preference)
    ↓
Input Validation & Preprocessing (NLTK)
    ├─ Tokenization
    ├─ Stopword removal
    └─ Lowercase normalization
    ↓
Feature Extraction (Bag-of-Words, TF-IDF)
    ↓
Question Generation
    ├─ Keyword extraction (top N by TF-IDF)
    ├─ Question template selection (15+ templates)
    ├─ Generate question from template + keywords
    └─ Create answer options + distractor selection
    ↓
Difficulty Classification (Logistic Regression Model)
    ├─ Load trained model from disk
    ├─ Extract features from generated question
    ├─ Predict difficulty (Easy/Medium/Hard)
    └─ Filter: adjust questions if not matching requested difficulty
    ↓
Create Quiz Document (8-10 questions)
    ↓
Insert into MongoDB.quizzes OR generate on-the-fly
    ↓
Return to frontend (JSON)
    ↓
Frontend renders quiz UI, user answers questions
```

**Quiz Attempt & Feedback Flow:**
```
User submits quiz answers
    ↓
Validate answers against quiz (MongoDB.quizzes lookup)
    ↓
Calculate Score (num_correct / total_questions * 100)
    ↓
Retrieve Explanation for each question (MongoDB.quizzes)
    ↓
Generate Personalized Feedback
    ├─ Load feedback templates (MongoDB.feedback_templates)
    ├─ Select template based on score range
    ├─ Inject: subject, topic, next_topic (parameter substitution)
    └─ Randomize among available templates
    ↓
Create quiz_attempts document with all results
    ↓
Update user_progress (MongoDB.user_progress)
    ├─ Increment attempts
    ├─ Update average scores
    ├─ Update weak topics
    └─ Calculate improvement percentage
    ↓
Insert into MongoDB.quiz_attempts
    ↓
Return results + feedback to frontend
    ↓
Frontend displays score, explanations, resources for weak areas
```

**Text Summarization Data Flow:**
```
User uploads/pastes text
    ↓
Text Extraction & Validation
    ├─ Extract from file (PDF, DOCX, TXT) or raw paste
    ├─ Validate length (200-10000 chars)
    └─ Clean whitespace, special characters
    ↓
Preprocessing (NLTK)
    ├─ Sentence tokenization
    ├─ Word tokenization
    └─ Padding sequences to max_length (256 tokens)
    ↓
Load Pre-trained GloVe Embeddings (100-dim, loaded at startup)
    ↓
Run Keras Neural Network (Encoder-Decoder)
    ├─ Load trained model from disk
    ├─ Pass padded sequences through encoder
    ├─ Encoder produces context vector
    └─ Decoder generates summary word-by-word
    ↓
Post-process Summary
    ├─ Remove padding tokens
    ├─ Join into readable text
    └─ Validate coherence
    ↓
Calculate Quality Metrics (ROUGE score)
    ├─ Optional: compare against reference summaries if available
    └─ Log metrics for model improvement
    ↓
Create summarization document
    ↓
Insert into MongoDB.summarizations
    ↓
Return summary to frontend (plain text)
    ↓
Frontend displays original + summary, user can copy/download
```

---

## 6. Data Management & MongoDB Specifics

### 6.1 Data Collection & Preparation

**Educational Content Data Sources:**

1. **Course Database (500+ Colleges):**
   - Source: APIs from 500+ college registrars (future enhancement) OR manual curation
   - Include: Course codes, names, descriptions, topics, prerequisites
   - Store in: MongoDB.courses collection
   - Volume: 50,000+ unique courses initially

2. **Topic & Curriculum Data:**
   - Source: College syllabi, textbook outlines, educational taxonomies
   - Include: Topic name, discipline, difficulty, learning objectives, concepts
   - Store in: MongoDB.topics collection
   - Volume: 10,000+ unique topics

3. **Educational Content Snippets:**
   - Source: Wikipedia, open educational resources, academic papers
   - Include: Text content, 500-3000 words per snippet
   - Store in: MongoDB (text collection or external blob storage with reference in DB)
   - Volume: 50,000+ snippets for ML training

4. **Question Dataset (for ML Training):**
   - Source: Public educational datasets, manually curated
   - Include: Question text, options, correct answer, difficulty label, category
   - Store in: MongoDB.quiz_questions collection (training data)
   - Volume: 5,000+ labeled questions initially, growing

5. **Curated Resource Database:**
   - Source: YouTube, Khan Academy, Coursera, arXiv, textbooks
   - Include: URL, title, description, type, subject, difficulty, rating
   - Store in: MongoDB.resources collection
   - Volume: 5,000+ high-quality resources

6. **GloVe Embeddings (Pre-trained):**
   - Source: Downloaded from official GloVe repository
   - Format: 100-dimensional word vectors (500K+ vocabulary)
   - Store: Local file system + loaded into memory at startup
   - Size: ~200MB for 100-dim model

7. **Feedback Template Library:**
   - Source: Manual creation by educators + crowdsourced templates
   - Include: Score ranges, templates, emotional tones, discipline-specific variations
   - Store: MongoDB.feedback_templates collection
   - Volume: 100+ templates across score ranges and tones

### 6.2 MongoDB Indexing Strategy

**Critical Indexes for Performance:**

```javascript
// users collection
db.users.createIndex({ "email": 1 }, { unique: true });
db.users.createIndex({ "college_email": 1 });
db.users.createIndex({ "college_name": 1 });

// study_plans collection
db.study_plans.createIndex({ "user_id": 1, "exam_date": 1 });
db.study_plans.createIndex({ "course_id": 1 });
db.study_plans.createIndex({ "status": 1 });

// quiz_attempts collection
db.quiz_attempts.createIndex({ "user_id": 1, "completed_at": -1 });
db.quiz_attempts.createIndex({ "topic_name": 1 });
db.quiz_attempts.createIndex({ "course_id": 1 });

// courses collection
db.courses.createIndex({ "course_code": 1 }, { unique: true });
db.courses.createIndex({ "course_name": 1 });
db.courses.createIndex({ "discipline": 1 });

// topics collection
db.topics.createIndex({ "course_id": 1, "topic_name": 1 });
db.topics.createIndex({ "difficulty_level": 1 });

// resources collection
db.resources.createIndex({ "related_topics": 1 });
db.resources.createIndex({ "resource_type": 1, "difficulty_level": 1 });
db.resources.createIndex({ "subject": 1 });

// user_progress collection
db.user_progress.createIndex({ "user_id": 1, "course_id": 1 });
```

### 6.3 Data Privacy & Security (College-Compliant)

**Privacy Considerations (FERPA/GDPR Compliant):**

- Student data protected under FERPA (Family Educational Rights and Privacy Act)
- No data shared with third parties without explicit consent
- Email data encrypted at rest (MongoDB encryption)
- Passwords hashed with bcrypt (12 salt rounds)
- Data retention: Keep user data while account active; 90-day deletion grace period
- Right to access: Users can download their data as JSON/CSV
- Right to deletion: Account deletion removes all personal data

**Security Measures:**

- **Authentication:**
  - JWT tokens (24-hour expiration)
  - Optional college SSO integration (OAuth 2.0 with college identity provider)
  - Email verification on signup
  
- **Data Protection:**
  - HTTPS/TLS for all communication
  - MongoDB encryption at rest (if using MongoDB Atlas)
  - bcrypt password hashing (12 rounds, salt)
  - API key rotation (if using external APIs)
  
- **Input Validation:**
  - Server-side validation on all inputs
  - SQL injection prevention (MongoDB uses documents, not SQL, but prevent injection attacks)
  - XSS prevention (sanitize user inputs before displaying)
  - Rate limiting: 100 requests/minute per IP (prevent brute force)
  
- **Access Control:**
  - CORS configured for frontend domain only
  - Role-based access: Users can only access their own data
  - MongoDB field-level permissions (if using MongoDB enterprise)
  
- **Compliance:**
  - FERPA compliance: Student records protected
  - CCPA compliance: California students' rights respected
  - GDPR compliance: EU users' rights respected
  - Academic integrity: Clear terms of service (tool for supplementary learning, not cheating)

**Audit & Monitoring:**

- MongoDB audit logs enabled (MongoDB Atlas feature)
- API request logging: All endpoints logged with timestamp, user ID, action
- Error logging: Sentry for production error tracking
- Monthly security audit: Review access logs, identify anomalies

---

## 7. Machine Learning Models & Implementation

### 7.1 Logistic Regression for Quiz Difficulty Classification

**Purpose:** Classify generated quiz questions as Easy, Medium, or Hard

**Training Data:**
- 1,000+ labeled questions with difficulty annotations
- Source: Educational datasets, manual labeling
- Features: Question length, vocabulary complexity, topic difficulty, question type

**Features (Bag-of-Words + Linguistic):**
```python
features = [
    "word_count",           # Total words in question
    "avg_word_length",      # Average characters per word
    "unique_words",         # Count of distinct words
    "tfidf_scores",         # TF-IDF of keywords (vectorized)
    "pos_tag_ratios",       # % nouns, verbs, adjectives
    "topic_difficulty",     # Pre-labeled topic complexity (0-1)
    "question_type",        # Encoded: definitional, applicative, proof
    "has_equation",         # Binary: contains math equation
]
```

**Model Training:**
```python
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import cross_val_score

# Train
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_train)
model = LogisticRegression(C=1.0, max_iter=1000, random_state=42)
model.fit(X_scaled, y_train)

# Evaluate
cv_scores = cross_val_score(model, X_scaled, y_train, cv=5, scoring='f1_weighted')
print(f"Cross-validation F1 Score: {cv_scores.mean():.3f} ± {cv_scores.std():.3f}")

# Test
y_pred = model.predict(X_test_scaled)
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')
print(f"Test Accuracy: {accuracy:.3f}, F1 Score: {f1:.3f}")

# Save model
import joblib
joblib.dump((model, scaler), 'models/difficulty_classifier.pkl')
```

**Target Performance:**
- Accuracy ≥ 85% on test set
- F1-score per class ≥ 0.80
- Precision ≥ 0.82 (minimize false positives/negatives)

**Usage in Production:**
- Loaded at Flask app startup
- Called during quiz generation to validate question difficulty
- If predicted difficulty ≠ requested, regenerate question

### 7.2 K-means Clustering for Topic Grouping & Resource Suggestion

**Purpose:** Group similar topics for resource recommendations and study plan coherence

**Clustering Input:**
- Topic descriptions (converted to numerical vectors using TF-IDF)
- K=50-100 clusters (optimal balance between granularity and usability)

**Implementation:**
```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Vectorize topics
tfidf = TfidfVectorizer(max_features=500, stop_words='english')
X = tfidf.fit_transform(topic_descriptions)

# Determine optimal K using silhouette score
silhouette_scores = []
for k in range(10, 101, 10):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X)
    score = silhouette_score(X, labels)
    silhouette_scores.append((k, score))

optimal_k = max(silhouette_scores, key=lambda x: x[1])[0]
print(f"Optimal K: {optimal_k}")

# Train final model
kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
topic_clusters = kmeans.fit_predict(X)

# Save model & vectorizer
joblib.dump((kmeans, tfidf), 'models/topic_clustering.pkl')
```

**Resource Matching Algorithm:**
```python
def suggest_resources(user_topic, resource_db):
    # Vectorize user topic query
    topic_vector = tfidf.transform([user_topic])
    
    # Find nearest cluster
    nearest_cluster = kmeans.predict(topic_vector)[0]
    
    # Get all topics in this cluster
    topics_in_cluster = [t for t, c in zip(all_topics, topic_clusters) if c == nearest_cluster]
    
    # Fetch resources linked to these topics from MongoDB
    resources = db.resources.find({"related_topics": {"$in": [t["_id"] for t in topics_in_cluster]}})
    
    # Rank by TF-IDF similarity + user ratings
    scored_resources = [(r, calculate_relevance_score(user_topic, r)) for r in resources]
    scored_resources.sort(key=lambda x: x[1], reverse=True)
    
    return [r for r, score in scored_resources[:5]]  # Top 5 resources
```

**Target Performance:**
- Silhouette score ≥ 0.55 (good cluster separation)
- Resource precision ≥ 80% (recommended resources match user topic)

### 7.3 Keras Neural Network for Text Summarization

**Architecture: Sequence-to-Sequence with Attention (Simplified)**

**Encoder:**
```python
from keras.models import Model
from keras.layers import Input, LSTM, Embedding, Bidirectional
from keras.layers import RepeatVector, Decoder, Attention

# Encoder
encoder_input = Input(shape=(max_encoder_seq_length,))
encoder_embedding = Embedding(vocab_size, embedding_dim, weights=glove_weights)(encoder_input)
encoder_lstm = Bidirectional(LSTM(hidden_dim, return_state=True))
encoder_outputs, state_h, state_c = encoder_lstm(encoder_embedding)
encoder_states = [state_h, state_c]

# Decoder
decoder_input = Input(shape=(max_decoder_seq_length,))
decoder_embedding = Embedding(vocab_size, embedding_dim, weights=glove_weights)(decoder_input)
decoder_lstm = LSTM(hidden_dim, return_sequences=True, return_state=True)
decoder_outputs, _, _ = decoder_lstm(decoder_embedding, initial_state=encoder_states)

# Attention layer (optional)
attention = Attention()
attention_output = attention([decoder_outputs, encoder_outputs])

# Output layer
decoder_dense = Dense(vocab_size, activation='softmax')
outputs = decoder_dense(attention_output)

# Model
model = Model([encoder_input, decoder_input], outputs)
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
```

**Training:**
```python
# Data preparation
X_train_encoder, X_train_decoder, y_train = prepare_training_data(summaries_dataset)

# Train
history = model.fit(
    [X_train_encoder, X_train_decoder], 
    y_train,
    epochs=20,
    batch_size=32,
    validation_split=0.2,
    callbacks=[EarlyStopping(monitor='val_loss', patience=3)]
)

# Save
model.save('models/summarizer_model.h5')
```

**Evaluation:**
```python
from rouge_score import rouge_scorer

scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)

rouge_scores = []
for original, reference_summary in test_set:
    predicted_summary = model.predict(original)
    scores = scorer.score(reference_summary, predicted_summary)
    rouge_scores.append(scores['rougeL'].fmeasure)

average_rouge_l = sum(rouge_scores) / len(rouge_scores)
print(f"Average ROUGE-L Score: {average_rouge_l:.3f}")
```

**Target Performance:**
- ROUGE-L score ≥ 0.65 (good semantic preservation)
- ROUGE-1 score ≥ 0.70
- Human evaluation: ≥ 4.0/5.0 readability and accuracy rating

### 7.4 NLP Pipeline: Keyword Extraction & Study Tips Generation

**Keyword Extraction (TF-IDF + NLTK):**
```python
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

# Extract keywords from topic content
tfidf = TfidfVectorizer(max_features=10, stop_words='english')
keywords = tfidf.fit_transform([topic_content]).toarray()
top_keywords = [word for word, score in sorted(keywords_dict.items(), key=lambda x: x[1], reverse=True)[:5]]

print(f"Top keywords for {topic}: {top_keywords}")
```

**Study Tips Generation (Template + Keywords):**
```python
study_tip_templates = {
    "review": "Review the concept of {keyword} thoroughly before moving forward.",
    "practice": "Practice {keyword} problems incrementally, starting with simple cases.",
    "visualize": "Visualize {keyword} graphically before diving into formal definitions.",
    "relate": "Relate {keyword} to real-world applications to deepen understanding.",
    "mistake": "Watch out for common mistake: confusing {keyword} with {related_keyword}.",
}

def generate_study_tips(topic, keywords, num_tips=3):
    tips = []
    random.shuffle(study_tip_templates.keys())
    for template_key in list(study_tip_templates.keys())[:num_tips]:
        template = study_tip_templates[template_key]
        tip = template.format(keyword=keywords[0], related_keyword=keywords[1] if len(keywords)>1 else "related concept")
        tips.append(tip)
    return tips

tips = generate_study_tips("Derivatives", ["chain rule", "product rule"])
```

**Target Performance:**
- Extracted keywords match topic (>90% precision)
- Generated tips are relevant and actionable (user rating ≥ 4.0/5.0)

---

## 8. Implementation Timeline (14 Weeks)

### Phase 1: Foundation & ML Model Development (Weeks 1-6)

**Week 1-2: Project Setup & Data Preparation**
- [ ] Flask app scaffolding and project structure
- [ ] MongoDB setup (local or Atlas) and schema design
- [ ] GitHub repo initialization with .gitignore
- [ ] Data collection: Educational content, questions, resources
- [ ] Data cleaning: Remove duplicates, normalize text
- [ ] Initial EDA: Subject distribution, text statistics, course variety

**Week 3-4: Machine Learning Model Development**
- [ ] Logistic regression model for quiz difficulty (training + evaluation)
- [ ] K-means clustering for topic grouping (silhouette optimization)
- [ ] Dataset creation for training (1000+ labeled questions)
- [ ] Model cross-validation and hyperparameter tuning
- [ ] Model persistence: Save trained models with joblib

**Week 5: Deep Learning & NLP Implementation**
- [ ] Download & setup GloVe embeddings (100-dim)
- [ ] Keras neural network for summarization (encoder-decoder)
- [ ] Train summarizer on text/summary pairs (5000+ pairs)
- [ ] NLTK pipeline: tokenization, keyword extraction, study tip generation
- [ ] NLP-based feedback template system setup

**Week 6: Backend API Development (Part 1)**
- [ ] Flask app structure: blueprints, config, logging
- [ ] MongoDB connection & PyMongo setup
- [ ] User authentication endpoints: `/api/auth/register`, `/api/auth/login`
- [ ] Database CRUD operations: users, courses, topics
- [ ] Input validation & error handling framework

### Phase 2: Backend APIs & Frontend Setup (Weeks 7-10)

**Week 7: Backend APIs (Part 2)**
- [ ] Study plan generation endpoint: `/api/study-plans` (POST)
- [ ] Quiz generation endpoint: `/api/quizzes` (POST)
- [ ] Text summarization endpoint: `/api/summarize` (POST)
- [ ] Resource suggestion endpoint: `/api/resources` (GET)
- [ ] Feedback generation integration
- [ ] Swagger/OpenAPI documentation

**Week 8: Frontend Setup & Core Pages**
- [ ] React/Next.js project setup
- [ ] Landing page + hero section (responsive design)
- [ ] Study plan generator form (multi-step form)
- [ ] Quiz interface (question display, answer submission, results)
- [ ] Summarization tool UI
- [ ] Tailwind CSS or Material-UI styling framework

**Week 9: Frontend-Backend Integration**
- [ ] Connect all API endpoints from frontend
- [ ] Axios configuration for auth & error handling
- [ ] Loading states and user feedback mechanisms
- [ ] Form validation and error display
- [ ] User authentication flow (login/signup)
- [ ] Dashboard layout (active plans, quiz history)

**Week 10: Testing & Polish**
- [ ] Unit tests (backend): Models, API endpoints (80% coverage target)
- [ ] Unit tests (frontend): Components, state management (60% coverage target)
- [ ] Integration testing: End-to-end user workflows
- [ ] Performance optimization: API latency, frontend bundle size
- [ ] Accessibility audit: WCAG 2.1 AA compliance
- [ ] UX refinement based on early user feedback

### Phase 3: Deployment & Launch (Weeks 11-14)

**Week 11: Deployment & DevOps Setup**
- [ ] Docker containerization (Dockerfile, docker-compose.yml)
- [ ] Database backup strategy (MongoDB Atlas daily snapshots)
- [ ] Deployment: Heroku OR AWS EC2 + MongoDB Atlas
- [ ] Environment variables & secrets management
- [ ] CI/CD pipeline: GitHub Actions (test & deploy on push)
- [ ] Monitoring setup: Sentry (errors), Datadog (performance)

**Week 12: Beta Testing & Feedback**
- [ ] Recruit 8-10 college student beta testers
- [ ] User testing sessions: Think-aloud protocol, feedback collection
- [ ] Bug fixes based on feedback
- [ ] Performance tuning: Optimize slow endpoints
- [ ] Security audit: Penetration testing, input validation review
- [ ] Documentation: User guide, API docs, development README

**Week 13: Final Polish & Launch Preparation**
- [ ] Address remaining bugs and edge cases
- [ ] Final UI/UX polish based on beta feedback
- [ ] Create promotional materials (screenshots, demo video)
- [ ] Final security review & compliance check (FERPA, GDPR)
- [ ] Load testing: Simulate 100+ concurrent users
- [ ] Backup & disaster recovery plan

**Week 14: Public Launch & Post-Launch Support**
- [ ] Final deployment to production
- [ ] Monitoring dashboards setup (traffic, errors, performance)
- [ ] Analytics integration (Google Analytics for user behavior)
- [ ] Social media/college announcements
- [ ] Email support system for user issues
- [ ] Post-launch monitoring: Fix bugs, collect feedback

---

## 9. Curriculum Alignment & Learning Outcomes

This capstone comprehensively covers all AI/ML curriculum topics:

### 9.1 Python Programming
- **Data structures:** Lists, dicts, tuples for plan/quiz representation
- **File I/O:** Reading/writing CSV, PDF, handling document uploads
- **String processing:** Text cleaning, normalization
- **Object-oriented design:** Classes for models, APIresources, database documents

### 9.2 Machine Learning (Logistic Regression, K-means)
- **Classification:** Logistic regression for question difficulty (Easy/Medium/Hard)
- **Clustering:** K-means for topic grouping and resource recommendation
- **Feature engineering:** TF-IDF, Bag-of-Words, linguistic features
- **Model evaluation:** Accuracy, F1-score, cross-validation, precision/recall
- **Hyperparameter tuning:** GridSearchCV, regularization (L1/L2)

### 9.3 Deep Learning (Neural Networks, GloVe Embeddings)
- **Neural network architecture:** Encoder-decoder for summarization
- **Embeddings:** GloVe pre-trained word vectors (100-dimensional)
- **LSTM/RNN:** Sequence modeling for text summarization
- **Training:** Backpropagation, gradient descent, loss functions
- **Regularization:** Dropout, early stopping to prevent overfitting

### 9.4 Natural Language Processing (NLTK)
- **Tokenization:** Sentence and word-level tokenization
- **Text preprocessing:** Stopword removal, stemming, lemmatization
- **Keyword extraction:** TF-IDF ranking, NLTK corpus usage
- **POS tagging:** Part-of-speech analysis for feature engineering
- **Semantic analysis:** Word embeddings, similarity metrics

### 9.5 Web Development
- **Frontend:** React/Next.js, responsive design, CSS frameworks
- **Backend:** Flask, REST APIs, HTTP methods (GET, POST, PUT, DELETE)
- **Authentication:** JWT tokens, password hashing, session management
- **Frontend-backend communication:** Axios, API integration, error handling
- **Database design:** MongoDB schema, CRUD operations, indexing

### 9.6 Database Management (MongoDB)
- **NoSQL design:** Document-based data modeling
- **Collections & documents:** Creating and managing MongoDB collections
- **Queries:** CRUD operations, filtering, aggregation pipeline (basic)
- **Indexing:** Creating indexes for query optimization
- **Transactions:** Multi-document ACID transactions (optional advanced)
- **Replication:** MongoDB Atlas automated backups and replication

### 9.7 Data Science & Analytics
- **EDA:** Exploratory data analysis, visualizations (pie charts, histograms)
- **Data cleaning:** Handling missing values, removing duplicates, outlier detection
- **Statistical analysis:** Descriptive statistics, distributions, hypothesis testing
- **Visualization:** Matplotlib/Seaborn for model training analysis
- **Performance metrics:** Confusion matrix, ROC curves, ROUGE scores

---

## 10. Success Criteria & Evaluation (College-Adjusted)

### 10.1 Quantitative Metrics

**Engagement Metrics:**
- ≥ 75% study plan completion rate (college students complete their plans)
- ≥ 80% quiz completion rate (once started, finish quiz)
- ≥ 15 minutes average session duration (deep engagement)
- ≥ 65% 7-day return rate (students come back)

**Quality Metrics:**
- ≥ 90% quiz relevance accuracy (college-level content match)
- ≥ 0.65 ROUGE-L score (summarization semantic preservation)
- ≥ 4.3/5.0 study plan realism rating (college-specific)
- ≥ 4.1/5.0 study tips relevance rating
- ≥ 4.4/5.0 feedback appropriateness rating

**Technical Metrics:**
- ≤ 2 second page load time (90th percentile)
- ≤ 3 second quiz generation latency
- ≤ 5 second study plan generation latency
- ≥ 99.5% system uptime (accounting for college calendar breaks)

**Model Performance:**
- Logistic regression: ≥ 85% accuracy on difficulty classification
- K-means: ≥ 0.55 silhouette score (good cluster separation)
- Summarization: ≥ 0.65 ROUGE-L score
- Quiz generation: ≥ 90% relevance (manual expert review)

### 10.2 Qualitative Evaluation

**User Feedback:**
- Post-study survey: 10 questions on usability, feature usefulness, NPS
- User interviews: 3-5 college student interviews (30 min each)
- Focus groups: Optional, 8-10 students discussing features

**Expert Review:**
- Educational pedagogy: Review by education expert (curriculum alignment, effectiveness)
- Technical review: Code quality, architecture, scalability assessment
- Security audit: Third-party penetration testing (optional)

### 10.3 Evaluation Milestones

| Phase | Timeframe | Focus | Pass Criteria |
|-------|-----------|-------|---------------|
| Alpha (Internal) | Week 10 | Core features, tech stability | All P0 features working, ≥ 90% uptime |
| Beta (Student) | Week 12 | Usability, content quality | ≥ 8 beta testers, ≥ 4.0/5.0 satisfaction |
| Launch (Public) | Week 14 | Growth, retention, real usage | ≥ 75% plan completion, ≥ 99.5% uptime |

---

## 11. Appendices

### 11.1 API Endpoints Summary

| Endpoint | Method | Purpose | Auth |
|----------|--------|---------|------|
| `/api/auth/register` | POST | Student signup | No |
| `/api/auth/login` | POST | Student login | No |
| `/api/auth/logout` | POST | Student logout | Yes |
| `/api/user/profile` | GET | Get user profile | Yes |
| `/api/courses` | GET | List all courses | Yes |
| `/api/study-plans` | POST | Generate study plan | Yes |
| `/api/study-plans/{id}` | GET | Retrieve study plan | Yes |
| `/api/study-plans/{id}/download` | GET | Download as PDF/CSV/ICS | Yes |
| `/api/quizzes` | POST | Generate quiz | Yes |
| `/api/quizzes/{id}/submit` | POST | Submit quiz answers | Yes |
| `/api/quizzes/{id}` | GET | Get quiz details | Yes |
| `/api/summarize` | POST | Summarize text | Yes |
| `/api/resources` | GET | Get resource recommendations | Yes |
| `/api/feedback` | POST | Generate personalized feedback | Yes |
| `/api/user/progress/{course_id}` | GET | Get user progress | Yes |
| `/api/dashboard` | GET | Get dashboard data | Yes |

### 11.2 MongoDB Setup Commands

```bash
# Install MongoDB (local)
# macOS
brew tap mongodb/brew
brew install mongodb-community

# Ubuntu
sudo apt-get install -y mongodb

# Start MongoDB
mongod --dbpath /path/to/data

# Or use MongoDB Atlas (cloud)
# Sign up at https://www.mongodb.com/cloud/atlas

# Connect with Python
from pymongo import MongoClient

client = MongoClient("mongodb+srv://user:password@cluster.mongodb.net/ai-study-pal")
db = client["ai-study-pal"]
```

### 11.3 Sample Deployment Commands

```bash
# Docker build & run
docker build -t ai-study-pal:latest .
docker run -p 5000:5000 -e MONGODB_URI="..." -e SECRET_KEY="..." ai-study-pal:latest

# Heroku deployment
heroku login
heroku create ai-study-pal
git push heroku main
heroku logs --tail

# Environment variables
heroku config:set MONGODB_URI="..."
heroku config:set SECRET_KEY="..."
```

### 11.4 Getting Started for College Students

**Prerequisites:**
- Python 3.9+ installed
- MongoDB installed or MongoDB Atlas account
- Node.js 16+ (for frontend)
- Git for version control
- VSCode or PyCharm (IDE)

**Quick Start:**

```bash
# Clone repo
git clone <capstone-repo>
cd ai-study-pal

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with MongoDB URI, SECRET_KEY, etc.

# Run migrations (if using Alembic)
flask db upgrade

# Start backend
flask run  # Server runs on http://localhost:5000

# Frontend setup (new terminal)
cd frontend
npm install
npm run dev  # Dev server runs on http://localhost:3000
```

**Key Files:**
- `backend/app.py` - Flask app entry point
- `backend/models/` - MongoDB document schemas
- `backend/routes/` - API endpoints
- `backend/ml_models/` - ML model training & inference
- `frontend/src/pages/` - React pages
- `frontend/src/components/` - Reusable components
- `docker-compose.yml` - Local development setup

---

## 12. Sign-Off & Submission

**Document Status:** Final for Bachelor's Capstone Submission  
**Date:** December 2025  
**Target Launch:** End of Spring Semester 2026

| Role | Completed |
|------|-----------|
| PRD Completeness | ✓ |
| Curriculum Alignment | ✓ |
| MongoDB Integration | ✓ |
| College Student Focus | ✓ |
| All Features Specified | ✓ |
| Implementation Timeline | ✓ |
| Risk Analysis | ✓ |

---

**Document Version History:**

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Dec 2025 | Initial PRD creation |
| 2.0 | Dec 2025 | Updated for MongoDB, college student focus, complete curriculum coverage |

---

**End of Document**

This comprehensive PRD covers:
✅ MongoDB as primary database  
✅ Bachelor college student audience  
✅ All curriculum topics (Python, ML, DL, NLP, Web Dev, Database)  
✅ 6 core features with user stories and acceptance criteria  
✅ Complete technical architecture  
✅ Data schema design in MongoDB  
✅ ML model specifications (Logistic Regression, K-means, Keras)  
✅ 14-week implementation timeline  
✅ College-specific success metrics  
✅ Privacy and security (FERPA/GDPR compliance)  
✅ Getting started guide for student developers
