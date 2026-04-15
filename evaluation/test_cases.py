TEST_CASES = [
    {
        "intent": "Follow up after meeting",
        "facts": ["Meeting on Monday", "Discussed AI system", "Waiting for feedback"],
        "tone": "professional",
        "reference": """Subject: Follow-up on Monday Meeting

Dear Sir,

I wanted to follow up on our meeting on Monday where we discussed the AI system. I am currently awaiting your feedback and would appreciate your thoughts.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Job application follow-up",
        "facts": ["Applied last week", "Role AI Engineer", "Very interested"],
        "tone": "polite",
        "reference": """Subject: Application Follow-up

Dear Hiring Manager,

I am writing to follow up on my application for the AI Engineer role submitted last week. I remain very interested and would appreciate any updates.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Request deadline extension",
        "facts": ["Deadline tomorrow", "Facing technical issue"],
        "tone": "urgent",
        "reference": """Subject: Urgent: Deadline Extension Request

Dear Sir,

Due to a technical issue, I cannot complete the task before the deadline tomorrow. I request a short extension.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Client proposal reminder",
        "facts": ["Sent proposal last week", "Need confirmation"],
        "tone": "formal",
        "reference": """Subject: Proposal Follow-up

Dear Client,

I am writing to follow up on the proposal sent last week. Kindly confirm receipt and share your feedback.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Team appreciation",
        "facts": ["Completed project", "Great teamwork"],
        "tone": "empathetic",
        "reference": """Subject: Appreciation

Dear Team,

Thank you for your great teamwork in completing the project. Your efforts are appreciated.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Meeting reschedule",
        "facts": ["Meeting today", "Conflict with another call"],
        "tone": "polite",
        "reference": """Subject: Rescheduling Meeting

Dear Sir,

Due to a conflict with another call, I request to reschedule today's meeting.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Request feedback",
        "facts": ["Submitted report", "Need feedback"],
        "tone": "professional",
        "reference": """Subject: Feedback Request

Dear Sir,

I have submitted the report and would appreciate your feedback.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Internship enquiry",
        "facts": ["Interested in AI internship", "Strong Python skills"],
        "tone": "formal",
        "reference": """Subject: Internship Enquiry

Dear Hiring Manager,

I am interested in an AI internship. I have strong Python skills and would like to contribute.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Bug report",
        "facts": ["App crashing", "Occurs on login"],
        "tone": "urgent",
        "reference": """Subject: Urgent: App Crash

Dear Team,

The app is crashing during login. This needs immediate attention.

Best regards,
[Your Name]"""
    },
    {
        "intent": "Project kickoff email",
        "facts": ["Project starts Monday", "Team assigned"],
        "tone": "professional",
        "reference": """Subject: Project Kickoff

Dear Team,

The project starts Monday and the team has been assigned.

Best regards,
[Your Name]"""
    }
]