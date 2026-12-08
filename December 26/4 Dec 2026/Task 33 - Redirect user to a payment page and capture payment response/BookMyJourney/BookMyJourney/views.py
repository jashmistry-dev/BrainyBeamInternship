from django.shortcuts import render, redirect, get_object_or_404
from accounts.forms import TourBookingForm
from accounts.models import TourPackage, MyUser,TourBooking
import razorpay
from django.conf import settings
from django.contrib import messages
from django.views.decorators.http import require_POST 

razorpay_client = razorpay.Client(
    auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    )
)

def home(request):
    packages = TourPackage.objects.all()
    return render(request, 'home.html',{
        'packages': packages
    })

    
def about(request):
    return render(request, 'about.html')


def login(request):
    return render(request, 'login.html')

    
def register(request):
    return render(request, 'register.html')

def packages(request):
    search = request.GET.get('location', '')

    packages = TourPackage.objects.all()

    if search:
        packages = packages.filter(
            location__icontains=search
        )

    return render(request, 'packages.html', {
        'packages': packages,
        'search': search
    })
def package_detail(request, package_id):
    package = get_object_or_404(
        TourPackage,
        id=package_id
    )

    form = TourBookingForm()

    return render(request, 'tour_details.html', {
        'package': package,
        'form': form
    })

def book_tour(request, package_id):
    package = get_object_or_404(TourPackage, id=package_id)

    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(MyUser, id=user_id)

    if request.method == 'POST':
        form = TourBookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.package = package
            booking.user = user
            booking.save()

            # Amount in paise (price per guest)
            amount = int(package.price * booking.guests * 100)

            try:
                order = razorpay_client.order.create(data={
                    'amount': amount,
                    'currency': 'INR',
                    'receipt': f'booking_{booking.id}',
                    'notes': {
                        'booking_id': str(booking.id),
                        'package': package.name
                    }
                })

                booking.razorpay_order_id = order['id']
                booking.save(update_fields=['razorpay_order_id'])

                return render(request, 'payment.html', {
                    'booking': booking,
                    'package': package,
                    'razorpay_key_id': settings.RAZORPAY_KEY_ID,
                    'razorpay_order_id': order['id'],
                    'razorpay_amount': order['amount'],
                    'razorpay_currency': order['currency'],
                })

            except Exception as error:
                print("Razorpay Error:", error)
                booking.delete()
                form.add_error(
                    None,
                    "Unable to create payment order. Please try again."
                )

    else:
        form = TourBookingForm()

    return render(request, 'tour_details.html', {
        'form': form,
        'package': package
    })
    package = get_object_or_404(
        TourPackage,
        id=package_id
    )

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = get_object_or_404(MyUser, id=user_id)

    if request.method == 'POST':
        form = TourBookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.package = package
            booking.user = user
            booking.save()

            return redirect(
                'package_detail',
                package_id=package.id
            )
    else:
        form = TourBookingForm()

    return render(request, 'tour_details.html', {
        'form': form,
        'package': package
    })


@require_POST
def verify_payment(request, booking_id):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = get_object_or_404(MyUser, id=user_id)

    booking = get_object_or_404(
        TourBooking,
        id=booking_id,
        user=user
    )

    payment_id = request.POST.get('razorpay_payment_id')
    order_id = request.POST.get('razorpay_order_id')
    signature = request.POST.get('razorpay_signature')

    if not all([payment_id, order_id, signature]):
        messages.error(request, "Payment response is incomplete.")
        return redirect('package_detail', package_id=booking.package.id)

    if order_id != booking.razorpay_order_id:
        messages.error(request, "Invalid payment order.")
        return redirect('package_detail', package_id=booking.package.id)

    try:
        razorpay_client.utility.verify_payment_signature({
            'razorpay_order_id': booking.razorpay_order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        })

        booking.razorpay_payment_id = payment_id
        booking.razorpay_signature = signature
        booking.status = 'confirmed'

        booking.save()

        messages.success(
            request,
            "Payment successful! Your tour booking is confirmed."
        )

        return redirect(
            'package_detail',
            package_id=booking.package.id
        )

    except razorpay.errors.SignatureVerificationError:
        messages.error(request, "Payment verification failed.")
        return redirect('package_detail', package_id=booking.package.id)