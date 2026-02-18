from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from base.models import Blog
from django.conf import settings
from users.models import Not_method
from organization.models import Chereta

class Command(BaseCommand):
    help = 'Sends email notifications for posts created in the last 12 hours'

    def handle(self, *args, **options):
        now = timezone.now()
        
        # Look for posts created in the last 12 hours
        twelve_hours_ago = now - timedelta(hours=12)
        
        self.stdout.write(f"Current time: {now}")
        self.stdout.write(f"Looking for posts since: {twelve_hours_ago}")
        
        # Get posts from last 12 hours that haven't been notified
        posts = Blog.objects.filter(
            posted_at__gte=twelve_hours_ago,  # Posts from last 12 hours
            notification_sent=False
        )
        
        bid_posts = Chereta.objects.filter(
            created_at__gte=twelve_hours_ago,  # Posts from last 12 hours
            notification_sent=False
        )
        
        self.stdout.write(f"Found {posts.count()} blog posts and {bid_posts.count()} chereta posts from last 12 hours")
        
        # Debug: Show the posts found
        if posts.exists():
            self.stdout.write("Blog posts found:")
            for post in posts:
                hours_ago = (now - post.posted_at).total_seconds() / 3600
                self.stdout.write(f"  Post {post.id}: {post.posted_at} ({hours_ago:.1f} hours ago)")
        
        if bid_posts.exists():
            self.stdout.write("Chereta posts found:")
            for post in bid_posts:
                hours_ago = (now - post.created_at).total_seconds() / 3600
                self.stdout.write(f"  Post {post.id}: {post.created_at} ({hours_ago:.1f} hours ago)")
        
        if not posts and not bid_posts:
            self.stdout.write("No posts to notify about from the last 12 hours")
            return
        
        # Get notification recipients
        not_recipients = Not_method.objects.filter(user__typ=2).select_related('user')
        recipient_emails = [not_obj.user.email for not_obj in not_recipients if not_obj.user.email]
        
        if not recipient_emails:
            self.stdout.write("No recipients found with typ=2")
            return
        
        self.stdout.write(f"Sending to {len(recipient_emails)} recipients")
        
        # Process Blog posts
        for post in posts:
            try:
                send_mail(
                    subject=f"New Blog Post: {post.title}",
                    message=f"A new blog post was created:\n\nTitle: {post.title}\n\n{post.text[:200]}...",
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=recipient_emails,
                    fail_silently=False,
                )
                
                post.notification_sent = True
                post.save()
                self.stdout.write(f"✓ Sent notification for blog post: {post.title}")
                
            except Exception as e:
                self.stderr.write(f"✗ Error sending notification for blog post {post.id}: {str(e)}")

        # Process Chereta posts
        for bid_post in bid_posts:
            try:
                send_mail(
                    subject=f"New Chereta Post: {bid_post.title}",
                    message=f"A new chereta post was created:\n\nTitle: {bid_post.title}\n\n{bid_post.description[:200]}...",
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=recipient_emails,
                    fail_silently=False,
                )
                
                bid_post.notification_sent = True
                bid_post.save()
                self.stdout.write(f"✓ Sent notification for chereta post: {bid_post.title}")
                
            except Exception as e:
                self.stderr.write(f"✗ Error sending notification for chereta post {bid_post.id}: {str(e)}")
        
        self.stdout.write("Notification process completed!")