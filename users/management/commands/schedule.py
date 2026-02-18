from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from base.models import Blog
from organization.models import Chereta
from django.core.mail import send_mail
from django.conf import settings
from users.models import Chapa_Data
import requests
bot_token="7681646908:AAHcLx2etIpjpRM1hIJG3y7SHaNd-XpQh6k"
def send_message(chats_id,msg):
    return requests.get(f"https://api.telegram.org/bot{bot_token}/sendMessage?chat_id={chats_id}&text={msg}")

class Command(BaseCommand):
    help = 'Description of what your command does'

    def handle(self, *args, **kwargs):
        chapa=Chapa_Data.objects.filter(state="payed")
        for cha in chapa:
            cha.sub_day=int(cha.sub_day)-1
            cha.save()
            if cha.sub_day<=0:
                cha.state="Expried"
                cha.save()
                chat_id="5792653413"
                ch_id=cha.user.chat_id
                msg=f"Dear {cha.user.first_name} Your subscription for mastawekia.net is expried please subscribe more "
                send_message(ch_id,msg)
                notf = timedelta(days=7)
                now = timezone.now()
                if cha.expiration_date<=now+notf:
                    msg=f"Dear {cha.user.first_name} Your subscription have to be expired within 7 days please subscribe more plan"
                    send_message(cha.user.chat_id,msg)
                    subject = 'Your Subscription is About to Expire'
                    message = f"Dear {cha.user.first_name},\n\n" f"Your subscription will expire on {cha.end_date} Please renew your subscription to continue enjoying our services."
            
                    send_mail(subject,message,settings.EMAIL_HOST_USER,[cha.user.email],fail_silently=False)

        self.stdout.write(self.style.SUCCESS('Successfully completed the task!'))
