from django.db import models

class BirdPrediction(models.Model):
    image = models.ImageField(upload_to='uploads/%Y/%m/%d/')
    predicted_species = models.CharField(max_length=200)
    confidence = models.FloatField()
    top_5_predictions = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    user_feedback = models.CharField(
        max_length=200, 
        blank=True, 
        null=True,
        help_text="Corrección manual del usuario si la IA falló"
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Predicción de Ave"
        verbose_name_plural = "Predicciones de Aves"

    def __str__(self):
        return f"{self.predicted_species} ({self.confidence:.2%})"
