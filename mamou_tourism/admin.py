from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import *

# Custom admin classes with enhanced functionality
class BaseModelAdmin(admin.ModelAdmin):
    readonly_fields = ('created_at', 'updated_at', 'created_by')
    list_filter = ('is_active', 'created_at', 'updated_at')
    
    def save_model(self, request, obj, form, change):
        if not change:  # Creating new object
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

@admin.register(AboutMain)
class AboutMainAdmin(BaseModelAdmin):
    list_display = ('title', 'is_active', 'created_at', 'updated_at')
    search_fields = ('title', 'description')
    fields = ('title', 'description', 'vision', 'mission', 'image', 'is_active')

@admin.register(SousPrefecture)
class SousPrefectureAdmin(BaseModelAdmin):
    list_display = ('name', 'title', 'number_of_districts', 'population', 'is_active', 'created_at')
    list_filter = BaseModelAdmin.list_filter + ('number_of_districts',)
    search_fields = ('name', 'title', 'description', 'chef_lieu')
    fields = ('name', 'title', 'description', 'image', 'number_of_districts', 
              'population', 'area_km2', 'chef_lieu', 'is_active')

@admin.register(Restaurant)
class RestaurantAdmin(BaseModelAdmin):
    list_display = ('name', 'cuisine_type', 'location', 'rating', 'phone_contact', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('cuisine_type', 'rating')
    search_fields = ('name', 'location', 'description')
    fields = ('name', 'image', 'location', 'cuisine_type', 'description', 
              'opening_hours', 'phone_contact', 'email_contact', 'price_range', 
              'rating', 'is_active')

@admin.register(Hotel)
class HotelAdmin(BaseModelAdmin):
    list_display = ('name', 'hotel_type', 'location', 'price_per_night', 'rating', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('hotel_type', 'rating')
    search_fields = ('name', 'location', 'description')
    fields = ('name', 'image', 'location', 'hotel_type', 'description', 
              'price_per_night', 'currency', 'phone_contact', 'email_contact', 
              'number_of_rooms', 'amenities', 'rating', 'is_active')

@admin.register(PlaceToVisit)
class PlaceToVisitAdmin(BaseModelAdmin):
    list_display = ('title', 'place_type', 'location', 'entry_fee', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('place_type',)
    search_fields = ('title', 'location', 'description')
    fields = ('title', 'image', 'description', 'location', 'place_type', 
              'best_time_to_visit', 'entry_fee', 'opening_hours', 'contact_info', 'is_active')

@admin.register(SportsMatch)
class SportsMatchAdmin(BaseModelAdmin):
    list_display = ('title', 'sport_type', 'team_home', 'team_away', 'match_date', 'status', 'venue')
    list_filter = BaseModelAdmin.list_filter + ('sport_type', 'status', 'match_date')
    search_fields = ('title', 'team_home', 'team_away', 'venue')
    date_hierarchy = 'match_date'
    fields = ('sport_type', 'title', 'team_home', 'team_away', 'match_date', 
              'venue', 'status', 'score_home', 'score_away', 'description', 
              'image', 'entry_fee', 'is_active')

@admin.register(Event)
class EventAdmin(BaseModelAdmin):
    list_display = ('title', 'event_type', 'event_date', 'location', 'organizer', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('event_type', 'event_date', 'registration_required')
    search_fields = ('title', 'description', 'organizer', 'location')
    date_hierarchy = 'event_date'
    fields = ('title', 'event_type', 'description', 'image', 'event_date', 
              'end_date', 'location', 'organizer', 'contact_phone', 'contact_email', 
              'entry_fee', 'max_participants', 'registration_required', 'is_active')

@admin.register(NewsArticle)
class NewsArticleAdmin(BaseModelAdmin):
    list_display = ('title', 'category', 'author', 'is_featured', 'views_count', 'created_at')
    list_filter = BaseModelAdmin.list_filter + ('category', 'is_featured', 'author')
    search_fields = ('title', 'description', 'content', 'author')
    date_hierarchy = 'created_at'
    fields = ('title', 'description', 'content', 'image', 'location', 
              'category', 'author', 'is_featured', 'is_active')
    readonly_fields = BaseModelAdmin.readonly_fields + ('views_count',)

@admin.register(School)
class SchoolAdmin(BaseModelAdmin):
    list_display = ('name', 'school_type', 'location', 'principal_name', 'phone_contact', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('school_type', 'founded_year')
    search_fields = ('name', 'location', 'principal_name', 'description')
    fields = ('name', 'image', 'location', 'school_type', 'description', 
              'principal_name', 'principal_image', 'phone_contact', 'email_contact', 
              'founded_year', 'student_capacity', 'is_active')

@admin.register(EducationStats)
class EducationStatsAdmin(BaseModelAdmin):
    list_display = ('year', 'total_schools', 'total_students', 'success_percentage', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('year',)
    search_fields = ('year',)
    fields = ('year', 'total_schools', 'total_students_girls', 'total_students_boys', 
              'exam_candidates', 'success_percentage', 'budget_allocated', 'is_active')

@admin.register(MairieNews)
class MairieNewsAdmin(BaseModelAdmin):
    list_display = ('title', 'is_urgent', 'created_at', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('is_urgent',)
    search_fields = ('title', 'description', 'content')
    date_hierarchy = 'created_at'
    fields = ('title', 'description', 'content', 'image', 'is_urgent', 'is_active')

@admin.register(ElectedOfficial)
class ElectedOfficialAdmin(BaseModelAdmin):
    list_display = ('name', 'title', 'phone_contact', 'email_contact', 'start_date', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('title', 'start_date')
    search_fields = ('name', 'custom_title', 'biography')
    fields = ('name', 'title', 'custom_title', 'image', 'phone_contact', 
              'email_contact', 'office_address', 'biography', 'start_date', 'is_active')

@admin.register(AdministrativeDocument)
class AdministrativeDocumentAdmin(BaseModelAdmin):
    list_display = ('title', 'document_type', 'fee_amount', 'processing_time', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('document_type', 'fee_amount')
    search_fields = ('title', 'description', 'required_documents')
    fields = ('document_type', 'title', 'description', 'required_documents', 
              'processing_time', 'fee_amount', 'currency', 'downloadable_form', 'is_active')

@admin.register(PoliceStation)
class PoliceStationAdmin(BaseModelAdmin):
    list_display = ('name', 'station_type', 'location', 'emergency_contact', 'commander_name', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('station_type',)
    search_fields = ('name', 'location', 'commander_name')
    fields = ('name', 'station_type', 'image', 'location', 'emergency_contact', 
              'regular_contact', 'commander_name', 'operating_hours', 'is_active')

@admin.register(ContactInfo)
class ContactInfoAdmin(BaseModelAdmin):
    list_display = ('organization_name', 'contact_type', 'phone_primary', 'email', 'is_active')
    list_filter = BaseModelAdmin.list_filter + ('contact_type',)
    search_fields = ('organization_name', 'email', 'address')
    fields = ('contact_type', 'organization_name', 'address', 'phone_primary', 
              'phone_secondary', 'email', 'website', 'operating_hours', 
              'map_coordinates', 'is_active')

@admin.register(ContactMessage)
class ContactMessageAdmin(BaseModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'replied', 'created_at')
    list_filter = BaseModelAdmin.list_filter + ('is_read', 'replied')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = BaseModelAdmin.readonly_fields + ('name', 'email', 'phone', 'subject', 'message')
    date_hierarchy = 'created_at'
    
    def has_add_permission(self, request):
        return False  # Don't allow adding messages through admin
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Editing existing message
            return self.readonly_fields + ('name', 'email', 'phone', 'subject', 'message')
        return self.readonly_fields

# Custom admin actions
def make_active(modeladmin, request, queryset):
    queryset.update(is_active=True)
make_active.short_description = "Activer les éléments sélectionnés"

def make_inactive(modeladmin, request, queryset):
    queryset.update(is_active=False)
make_inactive.short_description = "Désactiver les éléments sélectionnés"

# Add actions to all admin classes
for admin_class in [AboutMainAdmin, SousPrefectureAdmin, RestaurantAdmin, HotelAdmin, 
                   PlaceToVisitAdmin, SportsMatchAdmin, EventAdmin, NewsArticleAdmin, 
                   SchoolAdmin, EducationStatsAdmin, MairieNewsAdmin, ElectedOfficialAdmin, 
                   AdministrativeDocumentAdmin, PoliceStationAdmin, ContactInfoAdmin]:
    admin_class.actions = [make_active, make_inactive]