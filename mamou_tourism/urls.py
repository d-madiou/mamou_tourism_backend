from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'mamou_tourism'

# URL patterns for the API
urlpatterns = [
    # ========== DASHBOARD VIEWS ==========
    path('dashboard/summary/', views.dashboard_summary, name='dashboard-summary'),
    path('dashboard/activities/', views.recent_activities, name='recent-activities'),
    path('public/stats/', views.public_dashboard_stats, name='public-stats'),
    
    # ========== ABOUT SECTION ==========
    path('about/main/', views.AboutMainListCreateView.as_view(), name='about-main-list'),
    path('about/main/<int:pk>/', views.AboutMainDetailView.as_view(), name='about-main-detail'),
    path('about/sous-prefectures/', views.SousPrefectureListCreateView.as_view(), name='sous-prefecture-list'),
    path('about/sous-prefectures/<int:pk>/', views.SousPrefectureDetailView.as_view(), name='sous-prefecture-detail'),
    
    # ========== EXPLORE SECTION ==========
    path('explore/restaurants/', views.RestaurantListCreateView.as_view(), name='restaurant-list'),
    path('explore/restaurants/<int:pk>/', views.RestaurantDetailView.as_view(), name='restaurant-detail'),
    path('explore/hotels/', views.HotelListCreateView.as_view(), name='hotel-list'),
    path('explore/hotels/<int:pk>/', views.HotelDetailView.as_view(), name='hotel-detail'),
    path('explore/places/', views.PlaceToVisitListCreateView.as_view(), name='place-list'),
    path('explore/places/<int:pk>/', views.PlaceToVisitDetailView.as_view(), name='place-detail'),
    
    # ========== ACTUALITES SECTION ==========
    path('actualites/sports/matches/', views.SportsMatchListCreateView.as_view(), name='match-list'),
    path('actualites/sports/matches/<int:pk>/', views.SportsMatchDetailView.as_view(), name='match-detail'),
    path('actualites/events/', views.EventListCreateView.as_view(), name='event-list'),
    path('actualites/events/<int:pk>/', views.EventDetailView.as_view(), name='event-detail'),
    path('actualites/news/', views.NewsArticleListCreateView.as_view(), name='news-list'),
    path('actualites/news/<int:pk>/', views.NewsArticleDetailView.as_view(), name='news-detail'),
    
    # ========== EDUCATION SECTION ==========
    path('education/schools/', views.SchoolListCreateView.as_view(), name='school-list'),
    path('education/schools/<int:pk>/', views.SchoolDetailView.as_view(), name='school-detail'),
    path('education/stats/', views.EducationStatsListCreateView.as_view(), name='education-stats-list'),
    path('education/stats/<int:pk>/', views.EducationStatsDetailView.as_view(), name='education-stats-detail'),
    
    # ========== MAIRIE ET ADMINISTRATION ==========
    path('administration/mairie/news/', views.MairieNewsListCreateView.as_view(), name='mairie-news-list'),
    path('administration/mairie/news/<int:pk>/', views.MairieNewsDetailView.as_view(), name='mairie-news-detail'),
    path('administration/officials/', views.ElectedOfficialListCreateView.as_view(), name='official-list'),
    path('administration/officials/<int:pk>/', views.ElectedOfficialDetailView.as_view(), name='official-detail'),
    path('administration/documents/', views.AdministrativeDocumentListCreateView.as_view(), name='document-list'),
    path('administration/documents/<int:pk>/', views.AdministrativeDocumentDetailView.as_view(), name='document-detail'),
    path('administration/police/', views.PoliceStationListCreateView.as_view(), name='police-list'),
    path('administration/police/<int:pk>/', views.PoliceStationDetailView.as_view(), name='police-detail'),
    
    # ========== CONTACT SECTION ==========
    path('contact/info/', views.ContactInfoListCreateView.as_view(), name='contact-info-list'),
    path('contact/info/<int:pk>/', views.ContactInfoDetailView.as_view(), name='contact-info-detail'),
    path('contact/messages/', views.ContactMessageListCreateView.as_view(), name='contact-message-list'),
    path('contact/messages/<int:pk>/', views.ContactMessageDetailView.as_view(), name='contact-message-detail'),
]