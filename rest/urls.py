from django.urls import path
from .views import*


urlpatterns = [
 
    path('api/login/', CustomTokenObtainPairView.as_view(), name='login'),
    path('api/logout/', LogoutView.as_view(), name="logout"),
    path('api/forgot/password/', ForgotPasswordAPIView.as_view(), name='forgot-password'),
    path('api/student/register/', StudentRegisterAPIView.as_view(), name='customer-register'),
    path('api/student/activation/', StudentActivationAPIView.as_view(), name='customer-activation'),
    path('api/custom-package/create_order/', RazorpayOrderAPIView.as_view(), name='create_order'),
    path('api/custom-package/verify_payment/', TransactionAPIView.as_view(), name='verify_payment'),
    path('api/students/', StudentListAPIView.as_view(), name='student-list'),
    path('api/students/<int:pk>/', StudentDetailAPI.as_view(), name='student-detail'),
    path('api/class/', ClassListAPIView.as_view(), name='class-list'),

]