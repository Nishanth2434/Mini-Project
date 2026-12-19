from datetime import date
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q,Avg
from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_POST
from .models import Provider,Category,Booking,Review
from .forms import RegisterForm,ProviderForm,BookingForm,ReviewForm

def home(request):
 return render(request,'home.html',{'providers':Provider.objects.select_related('category').filter(verified=True)[:6],'categories':Category.objects.all()[:8]})
def discover(request):
 qs=Provider.objects.select_related('category').filter(verified=True)
 q=request.GET.get('q','').strip();city=request.GET.get('city','').strip();cat=request.GET.get('category','').strip()
 if q:qs=qs.filter(Q(business_name__icontains=q)|Q(description__icontains=q)|Q(area__icontains=q))
 if city:qs=qs.filter(city__icontains=city)
 if cat:qs=qs.filter(category_id=cat)
 return render(request,'discover.html',{'providers':qs,'categories':Category.objects.all(),'q':q,'city':city,'cat':cat})
def detail(request,pk):
 p=get_object_or_404(Provider,pk=pk,verified=True)
 return render(request,'detail.html',{'provider':p,'reviews':p.reviews.select_related('customer'),'rating':p.reviews.aggregate(avg=Avg('rating'))['avg']})
def register(request):
 form=RegisterForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  user=form.save();user.email=form.cleaned_data['email'];user.save();login(request,user);return redirect('dashboard')
 return render(request,'form.html',{'form':form,'heading':'Create your account','subheading':'Join the neighborhood service network'})
@login_required
def dashboard(request):
 return render(request,'dashboard.html',{'bookings':Booking.objects.filter(customer=request.user).select_related('provider').order_by('-created_at'),'incoming':Booking.objects.filter(provider__owner=request.user).select_related('customer','provider').order_by('-created_at')})
@login_required
def become_provider(request):
 instance=Provider.objects.filter(owner=request.user).first()
 form=ProviderForm(request.POST or None,instance=instance)
 if request.method=='POST' and form.is_valid():
  p=form.save(commit=False);p.owner=request.user;p.verified=False;p.save();messages.success(request,'Provider profile submitted for admin verification.');return redirect('dashboard')
 return render(request,'form.html',{'form':form,'heading':'List your service','subheading':'Reach customers in your neighborhood'})
@login_required
def book(request,pk):
 provider=get_object_or_404(Provider,pk=pk,verified=True)
 if provider.owner_id==request.user.id:
  messages.error(request,'You cannot book your own service.');return redirect('detail',pk=pk)
 form=BookingForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  booking=form.save(commit=False)
  if booking.requested_date<date.today():form.add_error('requested_date','Choose today or a future date.')
  else:
   booking.customer=request.user;booking.provider=provider;booking.save();messages.success(request,'Booking request sent.');return redirect('dashboard')
 return render(request,'form.html',{'form':form,'heading':'Request '+provider.business_name,'subheading':'The provider will review your booking request'})
@login_required
@require_POST
def update_booking(request,pk):
 booking=get_object_or_404(Booking,pk=pk,provider__owner=request.user)
 status=request.POST.get('status')
 transitions={'pending':{'accepted','cancelled'},'accepted':{'completed','cancelled'}}
 if status in transitions.get(booking.status,set()):booking.status=status;booking.save(update_fields=['status']);messages.success(request,'Booking updated.')
 else:messages.error(request,'Invalid status transition.')
 return redirect('dashboard')
@login_required
def review(request,pk):
 booking=get_object_or_404(Booking,pk=pk,customer=request.user,status='completed')
 if Review.objects.filter(booking=booking).exists():return redirect('dashboard')
 form=ReviewForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  item=form.save(commit=False);item.customer=request.user;item.provider=booking.provider;item.booking=booking;item.save();messages.success(request,'Review submitted.');return redirect('dashboard')
 return render(request,'form.html',{'form':form,'heading':'Review your service','subheading':'Share your experience with the community'})
