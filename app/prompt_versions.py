PROMPT_V1 = """
Write a {tone} email.

Intent: {intent}
Facts:
{facts}
"""

PROMPT_V2 = """
You are a senior corporate communication expert.

Write a professional and natural-sounding email.

REQUIREMENTS:
- Maintain a {tone} tone naturally (avoid robotic phrasing)
- Include ALL facts clearly
- Keep the email concise (80–120 words)
- Ensure readability and flow

FORMAT:
Subject: <short subject>

Dear <recipient>,

<body>

Best regards,
<sender>

Intent: {intent}
Facts:
{facts}
"""