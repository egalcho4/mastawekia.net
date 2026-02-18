from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags

def send_welcome_email(user_email, username, signup_date):
    subject = "Welcome to Our Website!"
    context = {
        'username': username,
        'signup_date': signup_date,
        'company_name': "Awesome Company"
    }
    
    # Render HTML content
    html_content = render_to_string('job/forgotlink.html', context)
    
    # Render text content (strip HTML tags)
    text_content = strip_tags(html_content)
    
    # Create email
    email = EmailMultiAlternatives(
        subject=subject,
        body=text_content,  # Fallback text version
        from_email=None,  # Uses DEFAULT_FROM_EMAIL
        to=[user_email]
    )
    
    # Attach HTML version
    email.attach_alternative(html_content, "text/html")
    
    # Send email
    email.send()