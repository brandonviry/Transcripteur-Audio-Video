from datetime import timedelta


def format_timestamp(seconds: float) -> str:
    """
    Convertit un temps en secondes en une chaîne formatée pour les sous-titres (SRT).
    
    Args:
        seconds (float): Temps en secondes, peut être None (traité comme 0.0).
        
    Returns:
        str: Chaîne au format "HH:MM:SS,mmm"
    """
    if seconds is None or seconds < 0:
        seconds = 0.0
    total_ms = int(round(seconds * 1000))
    hours = total_ms // 3600000
    minutes = (total_ms % 3600000) // 60000
    secs = (total_ms % 60000) // 1000
    ms = total_ms % 1000
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def write_txt(segments, out_path: str) -> str:
    """
    Écrit les segments de transcription dans un fichier texte.
    
    Args:
        segments (list): Liste des segments de transcription.
        out_path (str): Chemin du fichier de sortie.
        
    Returns:
        str: Chemin du fichier écrit.
    """
    with open(out_path, "w", encoding="utf-8") as f:
        for seg in segments:
            f.write(seg.text.strip() + "\n")
    return out_path


def write_srt(segments, out_path: str) -> str:
    """
    Écrit les segments de transcription dans un fichier SRT (sous-titres).
    
    Args:
        segments (list): Liste des segments de transcription.
        out_path (str): Chemin du fichier de sortie.
        
    Returns:
        str: Chemin du fichier écrit.
    """
    with open(out_path, "w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, start=1):
            f.write(str(i) + "\n")
            f.write(f"{format_timestamp(seg.start)} --> {format_timestamp(seg.end)}\n")
            f.write(seg.text.strip() + "\n\n")
    return out_path
