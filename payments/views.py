import stripe
from enrollments.models import Enrollment
from django.conf import settings
from django.shortcuts import redirect, get_object_or_404
from courses.models import Course
from .models import Payment

stripe.api_key = settings.STRIPE_SECRET_KEY

'''View to create a Stripe checkout session for a course payment'''
def create_checkout_session(request, course_slug):
    course = get_object_or_404(Course, slug=course_slug)
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'egp', 
                'product_data': {
                    'name': course.title,
                },
                'unit_amount': int(course.price * 100),
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url=f"http://127.0.0.1:8000/payments/success/?session_id={{CHECKOUT_SESSION_ID}}",
        cancel_url="http://127.0.0.1:8000/",
    )
    # Save payment record
    Payment.objects.create(
        user=request.user,
        course=course,
        amount=course.price,
        stripe_session_id=session.id
    )
    return redirect(session.url)


'''View to handle successful payment'''
def payment_success(request):
    session_id = request.GET.get('session_id')
    session = stripe.checkout.Session.retrieve(session_id)
    payment = Payment.objects.filter(stripe_session_id=session.id).first()
    if payment and session.payment_status == "paid":
        payment.is_paid = True
        payment.save()
        # Enroll user
        Enrollment.objects.get_or_create(
            user=payment.user,
            course=payment.course
        )
    return redirect('enrollments:my_enrollments')