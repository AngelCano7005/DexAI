from django.contrib import admin
from .models import BirdPrediction

@admin.register(BirdPrediction)
class BirdPredictionAdmin(admin.ModelAdmin):
    list_display = ['predicted_species', 'confidence', 'created_at', 'user_feedback']
    list_filter = ['predicted_species', 'created_at']
    search_fields = ['predicted_species', 'user_feedback']
    readonly_fields = ['created_at', 'top_5_predictions']
    list_editable = ['user_feedback']
