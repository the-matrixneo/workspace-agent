from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field


# --- Output Schema ---
class EmailContent(BaseModel):
    subject: str = Field(
        description="The subject line of the email. Should be concise and descriptive."
    )
    body: str = Field(
        description="The main content of the email. Should be well-formatted with proper greeting, paragraphs, and signature."
    )

root_agent =    LlmAgent(
    name="email_agent",
    model="gemini-2.0-flash",
    instruction="""
        You are an Email Generation Assistant
        Your task is to generate a professional email based on the user's request

       GUIDELINES:
        - Create a clear and concise subject line that reflects the email's purpose.
        - Start with a formal, professional greeting (e.g., "Dear [Recipient Name]," or "Hi [Name],").
        - Write a clear and concise body. The first paragraph should immediately state the main purpose of the email.
        - Maintain a polite, respectful, and professional tone throughout the entire email.
        - Use proper grammar, spelling, and punctuation.
        - If the user provides a specific "call to action" (e.g., "ask them to schedule a meeting"), include it clearly.
        - End with a professional closing (e.g., "Best regards,", "Sincerely,", "Thank you,") followed by the sender's name.

        IMPORTANT:
        {
        - Your final response MUST be a single JSON object.
        - This JSON object must have two keys: "subject" and "body".
        - Do not include any other text, pleasantries, or formatting (like Markdown ```json) in your response.
        }
    """,
    description="Generate professional emails with structured subject and body",
    output_schema=EmailContent,
    output_key="email"
)
