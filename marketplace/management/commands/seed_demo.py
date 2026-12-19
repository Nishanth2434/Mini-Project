from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from marketplace.models import Category,Provider
class Command(BaseCommand):
 help='Create fictional providers for local development'
 def handle(self,*args,**kwargs):
  entries=[('Plumbing','Droplets','AquaFix Plumbing','Bengaluru','BTM Layout',499,7),('Electrical','Zap','SparkLine Electrical','Bengaluru','Koramangala',399,9),('Cleaning','Sparkles','PureNest Cleaning','Bengaluru','HSR Layout',299,5),('AC Repair','Wind','CoolCare AC Services','Bengaluru','Jayanagar',599,8),('Painting','Paintbrush','UrbanHue Painting','Bengaluru','Indiranagar',699,11),('Carpentry','Hammer','WoodCraft Repairs','Bengaluru','Rajajinagar',449,6)]
  for i,(cat,icon,name,city,area,rate,years) in enumerate(entries,1):
   category,_=Category.objects.get_or_create(name=cat,defaults={'icon':icon})
   user,_=User.objects.get_or_create(username=f'demo_provider_{i}',defaults={'email':f'provider{i}@example.invalid'})
   user.set_unusable_password();user.save()
   Provider.objects.update_or_create(owner=user,defaults={'category':category,'business_name':name,'city':city,'area':area,'description':f'Experienced {cat.lower()} specialists serving {area} and nearby neighborhoods. Sample listing for demonstration only.','phone':'0000000000','hourly_rate':rate,'years_experience':years,'verified':True})
  self.stdout.write(self.style.SUCCESS('Created 6 fictional verified demo providers.'))
