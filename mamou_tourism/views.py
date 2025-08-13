from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Count
from datetime import datetime, timedelta
from .models import *
from .serializers import *

# Custom pagination class
class CustomPageNumberPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100

# ========== ABOUT SECTION VIEWS ==========
class AboutMainListCreateView(generics.ListCreateAPIView):
    queryset = AboutMain.objects.filter(is_active=True)
    serializer_class = AboutMainSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class AboutMainDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AboutMain.objects.all()
    serializer_class = AboutMainSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class SousPrefectureListCreateView(generics.ListCreateAPIView):
    queryset = SousPrefecture.objects.filter(is_active=True)
    serializer_class = SousPrefectureSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'title', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class SousPrefectureDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SousPrefecture.objects.all()
    serializer_class = SousPrefectureSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# ========== EXPLORE SECTION VIEWS ==========
class RestaurantListCreateView(generics.ListCreateAPIView):
    queryset = Restaurant.objects.filter(is_active=True)
    serializer_class = RestaurantSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['cuisine_type', 'location']
    search_fields = ['name', 'location', 'description']
    ordering_fields = ['name', 'rating', 'created_at']
    ordering = ['-rating', 'name']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class RestaurantDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class HotelListCreateView(generics.ListCreateAPIView):
    queryset = Hotel.objects.filter(is_active=True)
    serializer_class = HotelSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['hotel_type', 'location']
    search_fields = ['name', 'location', 'description']
    ordering_fields = ['name', 'price_per_night', 'rating', 'created_at']
    ordering = ['-rating', 'price_per_night']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class HotelDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class PlaceToVisitListCreateView(generics.ListCreateAPIView):
    queryset = PlaceToVisit.objects.filter(is_active=True)
    serializer_class = PlaceToVisitSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['place_type', 'location']
    search_fields = ['title', 'location', 'description']
    ordering_fields = ['title', 'created_at']
    ordering = ['title']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class PlaceToVisitDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PlaceToVisit.objects.all()
    serializer_class = PlaceToVisitSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# ========== ACTUALITES SECTION VIEWS ==========
class SportsMatchListCreateView(generics.ListCreateAPIView):
    queryset = SportsMatch.objects.filter(is_active=True)
    serializer_class = SportsMatchSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['sport_type', 'status', 'venue']
    search_fields = ['title', 'team_home', 'team_away', 'venue']
    ordering_fields = ['match_date', 'created_at']
    ordering = ['-match_date']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def get_queryset(self):
        queryset = super().get_queryset()
        # Filter by date range if provided
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        
        if start_date:
            queryset = queryset.filter(match_date__gte=start_date)
        if end_date:
            queryset = queryset.filter(match_date__lte=end_date)
            
        return queryset

class SportsMatchDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SportsMatch.objects.all()
    serializer_class = SportsMatchSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class EventListCreateView(generics.ListCreateAPIView):
    queryset = Event.objects.filter(is_active=True)
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['event_type', 'location']
    search_fields = ['title', 'description', 'organizer', 'location']
    ordering_fields = ['event_date', 'created_at', 'title']
    ordering = ['-event_date']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def get_queryset(self):
        queryset = super().get_queryset()
        # Filter upcoming events if requested
        upcoming = self.request.query_params.get('upcoming')
        if upcoming == 'true':
            queryset = queryset.filter(event_date__gte=datetime.now())
        return queryset

class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class NewsArticleListCreateView(generics.ListCreateAPIView):
    queryset = NewsArticle.objects.filter(is_active=True)
    serializer_class = NewsArticleSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'is_featured', 'author']
    search_fields = ['title', 'description', 'content', 'author']
    ordering_fields = ['created_at', 'views_count', 'title']
    ordering = ['-created_at']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class NewsArticleDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = NewsArticle.objects.all()
    serializer_class = NewsArticleSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.views_count += 1
        instance.save(update_fields=['views_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

# ========== EDUCATION SECTION VIEWS ==========
class SchoolListCreateView(generics.ListCreateAPIView):
    queryset = School.objects.filter(is_active=True)
    serializer_class = SchoolSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['school_type', 'location']
    search_fields = ['name', 'location', 'description', 'principal_name']
    ordering_fields = ['name', 'created_at', 'founded_year']
    ordering = ['name']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class SchoolDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class EducationStatsListCreateView(generics.ListCreateAPIView):
    queryset = EducationStats.objects.filter(is_active=True)
    serializer_class = EducationStatsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    ordering = ['-year']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class EducationStatsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = EducationStats.objects.all()
    serializer_class = EducationStatsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# ========== MAIRIE ET ADMINISTRATION VIEWS ==========
class MairieNewsListCreateView(generics.ListCreateAPIView):
    queryset = MairieNews.objects.filter(is_active=True)
    serializer_class = MairieNewsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    filterset_fields = ['is_urgent']
    search_fields = ['title', 'description', 'content']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class MairieNewsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MairieNews.objects.all()
    serializer_class = MairieNewsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ElectedOfficialListCreateView(generics.ListCreateAPIView):
    queryset = ElectedOfficial.objects.filter(is_active=True)
    serializer_class = ElectedOfficialSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['title']
    search_fields = ['name', 'custom_title', 'biography']
    ordering_fields = ['name', 'start_date', 'created_at']
    ordering = ['title', 'name']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class ElectedOfficialDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ElectedOfficial.objects.all()
    serializer_class = ElectedOfficialSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class AdministrativeDocumentListCreateView(generics.ListCreateAPIView):
    queryset = AdministrativeDocument.objects.filter(is_active=True)
    serializer_class = AdministrativeDocumentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['document_type']
    search_fields = ['title', 'description', 'required_documents']
    ordering_fields = ['title', 'fee_amount', 'created_at']
    ordering = ['document_type', 'title']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class AdministrativeDocumentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AdministrativeDocument.objects.all()
    serializer_class = AdministrativeDocumentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class PoliceStationListCreateView(generics.ListCreateAPIView):
    queryset = PoliceStation.objects.filter(is_active=True)
    serializer_class = PoliceStationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['station_type', 'location']
    search_fields = ['name', 'location', 'commander_name']
    ordering_fields = ['name', 'station_type', 'created_at']
    ordering = ['station_type', 'name']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class PoliceStationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PoliceStation.objects.all()
    serializer_class = PoliceStationSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# ========== CONTACT SECTION VIEWS ==========
class ContactInfoListCreateView(generics.ListCreateAPIView):
    queryset = ContactInfo.objects.filter(is_active=True)
    serializer_class = ContactInfoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['contact_type']
    search_fields = ['organization_name', 'address', 'email']
    ordering_fields = ['organization_name', 'contact_type', 'created_at']
    ordering = ['contact_type', 'organization_name']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class ContactInfoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactInfo.objects.all()
    serializer_class = ContactInfoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ContactMessageListCreateView(generics.ListCreateAPIView):
    queryset = ContactMessage.objects.filter(is_active=True)
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['is_read', 'replied']
    search_fields = ['name', 'email', 'subject', 'message']
    ordering_fields = ['created_at', 'name', 'subject']
    ordering = ['-created_at']
    pagination_class = CustomPageNumberPagination

    def perform_create(self, serializer):
        # Contact messages don't need authentication to create
        serializer.save()

class ContactMessageDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.IsAuthenticated]  # Admin only for viewing messages

# ========== DASHBOARD AND STATISTICS VIEWS ==========
@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def dashboard_summary(request):
    """Get dashboard overview statistics"""
    
    # Get current date for filtering
    today = datetime.now().date()
    week_ago = today - timedelta(days=7)
    
    # Calculate totals
    summary_data = {
        'total_restaurants': Restaurant.objects.filter(is_active=True).count(),
        'total_hotels': Hotel.objects.filter(is_active=True).count(),
        'total_places': PlaceToVisit.objects.filter(is_active=True).count(),
        'total_events': Event.objects.filter(is_active=True).count(),
        'total_matches': SportsMatch.objects.filter(is_active=True).count(),
        'total_news': NewsArticle.objects.filter(is_active=True).count(),
        'total_schools': School.objects.filter(is_active=True).count(),
        'unread_messages': ContactMessage.objects.filter(is_read=False).count(),
        
        # Recent activity
        'recent_events': Event.objects.filter(
            is_active=True, 
            created_at__gte=week_ago
        ).count(),
        'upcoming_matches': SportsMatch.objects.filter(
            is_active=True,
            match_date__gte=today,
            status='scheduled'
        ).count(),
        'featured_news': NewsArticle.objects.filter(
            is_active=True,
            is_featured=True
        ).count(),
    }
    
    serializer = DashboardSummarySerializer(summary_data)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def recent_activities(request):
    """Get recent activities for dashboard"""
    limit = int(request.query_params.get('limit', 10))
    
    # Get recent items from different models
    recent_news = NewsArticle.objects.filter(is_active=True).order_by('-created_at')[:limit]
    recent_events = Event.objects.filter(is_active=True).order_by('-created_at')[:limit]
    recent_matches = SportsMatch.objects.filter(is_active=True).order_by('-created_at')[:limit]
    
    activities = []
    
    # Add news activities
    for news in recent_news:
        activities.append({
            'type': 'news',
            'id': news.id,
            'title': news.title,
            'description': news.description[:100] + '...' if len(news.description) > 100 else news.description,
            'created_at': news.created_at,
            'category': news.get_category_display()
        })
    
    # Add event activities
    for event in recent_events:
        activities.append({
            'type': 'event',
            'id': event.id,
            'title': event.title,
            'description': event.description[:100] + '...' if len(event.description) > 100 else event.description,
            'created_at': event.created_at,
            'event_date': event.event_date
        })
    
    # Add match activities
    for match in recent_matches:
        activities.append({
            'type': 'match',
            'id': match.id,
            'title': match.title,
            'description': f"{match.team_home} vs {match.team_away}",
            'created_at': match.created_at,
            'match_date': match.match_date,
            'sport': match.get_sport_type_display()
        })
    
    # Sort by created_at and limit
    activities = sorted(activities, key=lambda x: x['created_at'], reverse=True)[:limit]
    
    return Response({'activities': activities})

@api_view(['GET'])
def public_dashboard_stats(request):
    """Public statistics for frontend display"""
    
    stats = {
        'total_restaurants': Restaurant.objects.filter(is_active=True).count(),
        'total_hotels': Hotel.objects.filter(is_active=True).count(),
        'total_places': PlaceToVisit.objects.filter(is_active=True).count(),
        'upcoming_events': Event.objects.filter(
            is_active=True,
            event_date__gte=datetime.now()
        ).count(),
        'total_schools': School.objects.filter(is_active=True).count(),
    }
    
    return Response(stats)