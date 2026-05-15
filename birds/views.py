import os
from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from .forms import BirdImageForm
from .models import BirdPrediction
from .ai_predictor import get_classifier

def home(request):
    predictions = BirdPrediction.objects.all()[:10]

    if request.method == 'POST':
        form = BirdImageForm(request.POST, request.FILES)
        if form.is_valid():
            prediction = form.save(commit=False)
            prediction.save()

            try:
                classifier = get_classifier()
                image_path = prediction.image.path

                result = classifier.predict(image_path)

                prediction.predicted_species = result['predicted_species']
                prediction.confidence = result['confidence']
                prediction.top_5_predictions = result['top_5']
                prediction.save()

                messages.success(
                    request, 
                    f"✅ Identificado: {result['predicted_species']} "
                    f"({result['confidence']*100:.1f}% de confianza)"
                )
                return redirect('result', pk=prediction.pk)

            except Exception as e:
                messages.error(request, f"Error en la predicción: {str(e)}")
                prediction.delete()
                return redirect('home')
    else:
        form = BirdImageForm()

    return render(request, 'birds/upload.html', {
        'form': form,
        'predictions': predictions,
        'app_name': 'DexAI'
    })

def result(request, pk):
    prediction = BirdPrediction.objects.get(pk=pk)
    return render(request, 'birds/result.html', {
        'prediction': prediction,
        'top_5': prediction.top_5_predictions,
        'app_name': 'DexAI'
    })

def feedback(request, pk):
    if request.method == 'POST':
        correct_species = request.POST.get('correct_species')
        prediction = BirdPrediction.objects.get(pk=pk)
        prediction.user_feedback = correct_species
        prediction.save()
        messages.success(request, "¡Gracias por tu feedback! Ayudas a mejorar DexAI.")
        return redirect('home')
