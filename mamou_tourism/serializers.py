from rest_framework import serializers
from .models import *

# ========== BASE SERIALIZERS ==========
class BaseSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        fields = ['id', 'created_at', 'updated_at', 'is_active', 'created_by', 'created_by_name']

# ========== ABOUT SECTION ==========
class AboutMainSerializer(BaseSerializer):
    class Meta:
        model = AboutMain
        fields = BaseSerializer.Meta.fields + [
            'title', 'description', 'image', 'vision', 'mission'
        ]

class SousPrefectureSerializer(BaseSerializer):
    class Meta:
        model = SousPrefecture
        fields = BaseSerializer.Meta.fields + [
            'name', 'title', 'description', 'image', 'number_of_districts',
            'population', 'area_km2', 'chef_lieu'
        ]

# ========== EXPLORE SECTION ==========
class RestaurantSerializer(BaseSerializer):
    cuisine_type_display = serializers.CharField(source='get_cuisine_type_display', read_only=True)
    
    class Meta:
        model = Restaurant
        fields = BaseSerializer.Meta.fields + [
            'name', 'image', 'location', 'cuisine_type', 'cuisine_type_display',
            'description', 'opening_hours', 'phone_contact', 'email_contact',
            'price_range', 'rating'
        ]

class HotelSerializer(BaseSerializer):
    hotel_type_display = serializers.CharField(source='get_hotel_type_display', read_only=True)
    
    class Meta:
        model = Hotel
        fields = BaseSerializer.Meta.fields + [
            'name', 'image', 'location', 'hotel_type', 'hotel_type_display',
            'description', 'price_per_night', 'currency', 'phone_contact',
            'email_contact', 'number_of_rooms', 'amenities', 'rating'
        ]

class PlaceToVisitSerializer(BaseSerializer):
    place_type_display = serializers.CharField(source='get_place_type_display', read_only=True)
    
    class Meta:
        model = PlaceToVisit
        fields = BaseSerializer.Meta.fields + [
            'title', 'image', 'description', 'location', 'place_type',
            'place_type_display', 'best_time_to_visit', 'entry_fee',
            'opening_hours', 'contact_info'
        ]

# ========== ACTUALITES SECTION ==========
class SportsMatchSerializer(BaseSerializer):
    sport_type_display = serializers.CharField(source='get_sport_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = SportsMatch
        fields = BaseSerializer.Meta.fields + [
            'sport_type', 'sport_type_display', 'title', 'team_home', 'team_away',
            'match_date', 'venue', 'status', 'status_display', 'score_home',
            'score_away', 'description', 'image', 'entry_fee'
        ]

class EventSerializer(BaseSerializer):
    event_type_display = serializers.CharField(source='get_event_type_display', read_only=True)
    
    class Meta:
        model = Event
        fields = BaseSerializer.Meta.fields + [
            'title', 'event_type', 'event_type_display', 'description', 'image',
            'event_date', 'end_date', 'location', 'organizer', 'contact_phone',
            'contact_email', 'entry_fee', 'max_participants', 'registration_required'
        ]

class NewsArticleSerializer(BaseSerializer):
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    
    class Meta:
        model = NewsArticle
        fields = BaseSerializer.Meta.fields + [
            'title', 'description', 'content', 'image', 'location',
            'category', 'category_display', 'author', 'is_featured', 'views_count'
        ]

# ========== EDUCATION SECTION ==========
class SchoolSerializer(BaseSerializer):
    school_type_display = serializers.CharField(source='get_school_type_display', read_only=True)
    
    class Meta:
        model = School
        fields = BaseSerializer.Meta.fields + [
            'name', 'image', 'location', 'school_type', 'school_type_display',
            'description', 'principal_name', 'principal_image', 'phone_contact',
            'email_contact', 'founded_year', 'student_capacity'
        ]

class EducationStatsSerializer(BaseSerializer):
    total_students = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = EducationStats
        fields = BaseSerializer.Meta.fields + [
            'year', 'total_schools', 'total_students_girls', 'total_students_boys',
            'total_students', 'exam_candidates', 'success_percentage', 'budget_allocated'
        ]

# ========== MAIRIE ET ADMINISTRATION ==========
class MairieNewsSerializer(BaseSerializer):
    class Meta:
        model = MairieNews
        fields = BaseSerializer.Meta.fields + [
            'title', 'description', 'content', 'image', 'is_urgent'
        ]

class ElectedOfficialSerializer(BaseSerializer):
    title_display = serializers.CharField(source='get_title_display', read_only=True)
    
    class Meta:
        model = ElectedOfficial
        fields = BaseSerializer.Meta.fields + [
            'name', 'title', 'title_display', 'custom_title', 'image',
            'phone_contact', 'email_contact', 'office_address', 'biography', 'start_date'
        ]

class AdministrativeDocumentSerializer(BaseSerializer):
    document_type_display = serializers.CharField(source='get_document_type_display', read_only=True)
    
    class Meta:
        model = AdministrativeDocument
        fields = BaseSerializer.Meta.fields + [
            'document_type', 'document_type_display', 'title', 'description',
            'required_documents', 'processing_time', 'fee_amount', 'currency',
            'downloadable_form'
        ]

class PoliceStationSerializer(BaseSerializer):
    station_type_display = serializers.CharField(source='get_station_type_display', read_only=True)
    
    class Meta:
        model = PoliceStation
        fields = BaseSerializer.Meta.fields + [
            'name', 'station_type', 'station_type_display', 'image', 'location',
            'emergency_contact', 'regular_contact', 'commander_name', 'operating_hours'
        ]

# ========== CONTACT SECTION ==========
class ContactInfoSerializer(BaseSerializer):
    contact_type_display = serializers.CharField(source='get_contact_type_display', read_only=True)
    
    class Meta:
        model = ContactInfo
        fields = BaseSerializer.Meta.fields + [
            'contact_type', 'contact_type_display', 'organization_name', 'address',
            'phone_primary', 'phone_secondary', 'email', 'website',
            'operating_hours', 'map_coordinates'
        ]

class ContactMessageSerializer(BaseSerializer):
    class Meta:
        model = ContactMessage
        fields = BaseSerializer.Meta.fields + [
            'name', 'email', 'phone', 'subject', 'message', 'is_read', 'replied'
        ]

# ========== SUMMARY SERIALIZERS FOR DASHBOARD ==========
class DashboardSummarySerializer(serializers.Serializer):
    """Serializer for dashboard overview statistics"""
    total_restaurants = serializers.IntegerField()
    total_hotels = serializers.IntegerField()
    total_places = serializers.IntegerField()
    total_events = serializers.IntegerField()
    total_matches = serializers.IntegerField()
    total_news = serializers.IntegerField()
    total_schools = serializers.IntegerField()
    unread_messages = serializers.IntegerField()
    
    # Recent activity counts
    recent_events = serializers.IntegerField()
    upcoming_matches = serializers.IntegerField()
    featured_news = serializers.IntegerField()