from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from PIL import Image
import os

# Base model with common fields
class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        abstract = True

# ========== ABOUT SECTION ==========
class AboutMain(BaseModel):
    title = models.CharField(max_length=200, default="À propos de Mamou")
    description = models.TextField()
    image = models.ImageField(upload_to='about/main/')
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "About Main"
        verbose_name_plural = "About Main"

    def __str__(self):
        return self.title

class SousPrefecture(BaseModel):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='about/sous_prefecture/')
    number_of_districts = models.PositiveIntegerField()
    population = models.PositiveIntegerField(null=True, blank=True)
    area_km2 = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    chef_lieu = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name = "Sous-Préfecture"
        verbose_name_plural = "Sous-Préfectures"

    def __str__(self):
        return self.name

# ========== EXPLORE SECTION ==========
class Restaurant(BaseModel):
    CUISINE_TYPES = [
        ('local', 'Cuisine Locale'),
        ('african', 'Cuisine Africaine'),
        ('international', 'Cuisine Internationale'),
        ('fast_food', 'Fast Food'),
        ('traditional', 'Cuisine Traditionnelle'),
    ]
    
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='restaurants/')
    location = models.CharField(max_length=200)
    cuisine_type = models.CharField(max_length=20, choices=CUISINE_TYPES)
    description = models.TextField(blank=True)
    opening_hours = models.CharField(max_length=100)  # e.g., "08:00-22:00"
    phone_contact = models.CharField(max_length=20)
    email_contact = models.EmailField(blank=True)
    price_range = models.CharField(max_length=50, blank=True)  # e.g., "5000-15000 GNF"
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    
    def __str__(self):
        return self.name

class Hotel(BaseModel):
    HOTEL_TYPES = [
        ('hotel', 'Hôtel'),
        ('motel', 'Motel'),
        ('auberge', 'Auberge'),
        ('pension', 'Pension'),
        ('lodge', 'Lodge'),
    ]
    
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='hotels/')
    location = models.CharField(max_length=200)
    hotel_type = models.CharField(max_length=20, choices=HOTEL_TYPES)
    description = models.TextField(blank=True)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=10, default='GNF')
    phone_contact = models.CharField(max_length=20)
    email_contact = models.EmailField(blank=True)
    number_of_rooms = models.PositiveIntegerField(null=True, blank=True)
    amenities = models.TextField(blank=True)  # JSON or comma-separated
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    
    def __str__(self):
        return self.name

class PlaceToVisit(BaseModel):
    PLACE_TYPES = [
        ('nature', 'Site Naturel'),
        ('cultural', 'Site Culturel'),
        ('historical', 'Site Historique'),
        ('religious', 'Site Religieux'),
        ('recreational', 'Site Récréatif'),
    ]
    
    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to='places/')
    description = models.TextField()
    location = models.CharField(max_length=200)
    place_type = models.CharField(max_length=20, choices=PLACE_TYPES)
    best_time_to_visit = models.CharField(max_length=100, blank=True)
    entry_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    opening_hours = models.CharField(max_length=100, blank=True)
    contact_info = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name = "Place to Visit"
        verbose_name_plural = "Places to Visit"

    def __str__(self):
        return self.title

# ========== ACTUALITES SECTION ==========
class SportsMatch(BaseModel):
    SPORTS_TYPES = [
        ('football', 'Football'),
        ('volleyball', 'Volleyball'),
        ('basketball', 'Basketball'),
    ]
    
    STATUS_CHOICES = [
        ('scheduled', 'Programmé'),
        ('live', 'En cours'),
        ('finished', 'Terminé'),
        ('cancelled', 'Annulé'),
    ]
    
    sport_type = models.CharField(max_length=20, choices=SPORTS_TYPES)
    title = models.CharField(max_length=200)
    team_home = models.CharField(max_length=100)
    team_away = models.CharField(max_length=100)
    match_date = models.DateTimeField()
    venue = models.CharField(max_length=150)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    score_home = models.PositiveIntegerField(null=True, blank=True)
    score_away = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='sports/matches/', blank=True)
    entry_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    class Meta:
        verbose_name = "Match Sportif"
        verbose_name_plural = "Matchs Sportifs"
        ordering = ['-match_date']

    def __str__(self):
        return f"{self.team_home} vs {self.team_away} - {self.match_date.date()}"

class Event(BaseModel):
    EVENT_TYPES = [
        ('concert', 'Concert'),
        ('conference', 'Conférence'),
        ('formation', 'Formation'),
        ('ceremony', 'Cérémonie'),
        ('festival', 'Festival'),
        ('workshop', 'Atelier'),
        ('exhibition', 'Exposition'),
    ]
    
    title = models.CharField(max_length=200)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    description = models.TextField()
    image = models.ImageField(upload_to='events/')
    event_date = models.DateTimeField()
    end_date = models.DateTimeField(null=True, blank=True)
    location = models.CharField(max_length=200)
    organizer = models.CharField(max_length=150, blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    contact_email = models.EmailField(blank=True)
    entry_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    max_participants = models.PositiveIntegerField(null=True, blank=True)
    registration_required = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-event_date']

    def __str__(self):
        return self.title

class NewsArticle(BaseModel):
    CATEGORIES = [
        ('politics', 'Politique'),
        ('education', 'Éducation'),
        ('sports_news', 'Sports Actualités'),
        ('popular_activities', 'Activités Populaires'),
        ('health', 'Santé'),
        ('economy', 'Économie'),
        ('culture', 'Culture'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    content = models.TextField()  # Full article content
    image = models.ImageField(upload_to='news/')
    location = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORIES)
    author = models.CharField(max_length=100, blank=True)
    is_featured = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Article d'Actualité"
        verbose_name_plural = "Articles d'Actualités"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

# ========== EDUCATION SECTION ==========
class School(BaseModel):
    SCHOOL_TYPES = [
        ('primaire', 'École Primaire'),
        ('college', 'Collège'),
        ('lycee', 'Lycée'),
        ('universite', 'Université'),
        ('formation', 'Centre de Formation'),
    ]
    
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='schools/')
    location = models.CharField(max_length=200)
    school_type = models.CharField(max_length=20, choices=SCHOOL_TYPES)
    description = models.TextField(blank=True)
    principal_name = models.CharField(max_length=100)  # Principal or Proviseur
    principal_image = models.ImageField(upload_to='schools/principals/', blank=True)
    phone_contact = models.CharField(max_length=20)
    email_contact = models.EmailField(blank=True)
    founded_year = models.PositiveIntegerField(null=True, blank=True)
    student_capacity = models.PositiveIntegerField(null=True, blank=True)
    
    class Meta:
        verbose_name = "École"
        verbose_name_plural = "Écoles"

    def __str__(self):
        return self.name

class EducationStats(BaseModel):
    year = models.PositiveIntegerField(unique=True)
    total_schools = models.PositiveIntegerField()
    total_students_girls = models.PositiveIntegerField()
    total_students_boys = models.PositiveIntegerField()
    exam_candidates = models.PositiveIntegerField()
    success_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    budget_allocated = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    class Meta:
        verbose_name = "Statistiques Éducation"
        verbose_name_plural = "Statistiques Éducation"
        ordering = ['-year']

    def __str__(self):
        return f"Stats Éducation {self.year}"

    @property
    def total_students(self):
        return self.total_students_girls + self.total_students_boys

# ========== MAIRIE ET ADMINISTRATION ==========
class MairieNews(BaseModel):
    title = models.CharField(max_length=200)
    description = models.TextField()
    content = models.TextField()
    image = models.ImageField(upload_to='mairie/news/')
    is_urgent = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "Actualité Mairie"
        verbose_name_plural = "Actualités Mairie"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

class ElectedOfficial(BaseModel):
    OFFICIAL_TYPES = [
        ('maire', 'Maire'),
        ('adjoint', 'Adjoint au Maire'),
        ('conseiller', 'Conseiller Municipal'),
        ('prefet', 'Préfet'),
        ('gouverneur', 'Gouverneur'),
    ]
    
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=20, choices=OFFICIAL_TYPES)
    custom_title = models.CharField(max_length=100, blank=True)  # For custom titles
    image = models.ImageField(upload_to='officials/')
    phone_contact = models.CharField(max_length=20, blank=True)
    email_contact = models.EmailField(blank=True)
    office_address = models.CharField(max_length=200, blank=True)
    biography = models.TextField(blank=True)
    start_date = models.DateField(null=True, blank=True)
    
    class Meta:
        verbose_name = "Élu"
        verbose_name_plural = "Élus"

    def __str__(self):
        return f"{self.name} - {self.get_title_display()}"

class AdministrativeDocument(BaseModel):
    DOCUMENT_TYPES = [
        ('birth_certificate', 'Acte de Naissance'),
        ('marriage_certificate', 'Acte de Mariage'),
        ('death_certificate', 'Acte de Décès'),
        ('residence_certificate', 'Certificat de Résidence'),
        ('business_license', 'Licence Commerciale'),
        ('building_permit', 'Permis de Construire'),
    ]
    
    document_type = models.CharField(max_length=30, choices=DOCUMENT_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    required_documents = models.TextField()  # List of required docs
    processing_time = models.CharField(max_length=50)  # e.g., "3-5 jours"
    fee_amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=10, default='GNF')
    downloadable_form = models.FileField(upload_to='documents/forms/', blank=True)
    
    class Meta:
        verbose_name = "Document Administratif"
        verbose_name_plural = "Documents Administratifs"

    def __str__(self):
        return self.title

class PoliceStation(BaseModel):
    STATION_TYPES = [
        ('commissariat', 'Commissariat'),
        ('brigade', 'Brigade'),
        ('poste', 'Poste de Police'),
        ('gendarmerie', 'Gendarmerie'),
    ]
    
    name = models.CharField(max_length=150)
    station_type = models.CharField(max_length=20, choices=STATION_TYPES)
    image = models.ImageField(upload_to='police/', blank=True)
    location = models.CharField(max_length=200)
    emergency_contact = models.CharField(max_length=20)
    regular_contact = models.CharField(max_length=20, blank=True)
    commander_name = models.CharField(max_length=100, blank=True)
    operating_hours = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name = "Poste de Police"
        verbose_name_plural = "Postes de Police"

    def __str__(self):
        return self.name

# ========== CONTACT SECTION ==========
class ContactInfo(BaseModel):
    CONTACT_TYPES = [
        ('main_office', 'Bureau Principal'),
        ('tourism_office', 'Office de Tourisme'),
        ('emergency', 'Urgence'),
        ('customer_service', 'Service Client'),
    ]
    
    contact_type = models.CharField(max_length=20, choices=CONTACT_TYPES)
    organization_name = models.CharField(max_length=150)
    address = models.TextField()
    phone_primary = models.CharField(max_length=20)
    phone_secondary = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    website = models.URLField(blank=True)
    operating_hours = models.CharField(max_length=100, blank=True)
    map_coordinates = models.CharField(max_length=50, blank=True)  # lat,lng
    
    class Meta:
        verbose_name = "Contact Info"
        verbose_name_plural = "Contact Infos"

    def __str__(self):
        return f"{self.organization_name} - {self.get_contact_type_display()}"

class ContactMessage(BaseModel):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    replied = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "Message de Contact"
        verbose_name_plural = "Messages de Contact"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"