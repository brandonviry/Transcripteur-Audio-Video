from faster_whisper import WhisperModel


def load_model(model_name: str, device: str, compute_type: str) -> WhisperModel:
    """
    Charge le modèle Whisper
    
    Args:
        model_name: Nom du modèle (tiny, base, small, medium, large-v3)
        device: Device d'exécution (cpu, cuda, auto)
        compute_type: Type de calcul (float16, int8, etc.)
        
    Returns:
        Instance du modèle Whisper
    """
    return WhisperModel(model_name, device=device, compute_type=compute_type)


def transcribe_audio(model, audio_path: str, args):
    """
    Effectue la transcription audio
    
    Args:
        model: Modèle Whisper chargé
        audio_path: Chemin du fichier audio/vidéo
        args: Arguments de transcription
        
    Returns:
        segments: Liste des segments transcrits
        info: Informations sur la transcription
    """
    return model.transcribe(
        audio_path,
        language=args.language,
        vad_filter=args.vad,
        beam_size=args.beam_size,
        temperature=0.0
    )
