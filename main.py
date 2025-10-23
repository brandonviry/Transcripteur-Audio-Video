from src.transcriber import load_model, transcribe_audio
from src.formatter import write_txt, write_srt
from src.logger import setup_logging
# -*- coding: utf-8 -*-

import argparse
import os


def parse_args():
    """
    Parse les arguments CLI
    """
    parser = argparse.ArgumentParser(
        description="Transcrire une vidéo/audio en texte et SRT avec faster-whisper."
    )
    parser.add_argument("input", help="Chemin du fichier vidéo ou audio (mp4, mkv, mp3, wav, etc.)")
    parser.add_argument("--model", default="medium",
                        help="Taille du modèle: tiny | base | small | medium | large-v3 (par défaut: medium)")
    parser.add_argument("--language", default=None,
                        help="Code langue (ex: fr, en). None = détection auto.")
    parser.add_argument("--device", default="auto",
                        help="auto | cpu | cuda")
    parser.add_argument("--compute-type", default=None,
                        help="Typiquement: float16 (GPU), int8 / int8_float16 (CPU). None = auto raisonnable.")
    parser.add_argument("--vad", action="store_true",
                        help="Active un VAD (détection de voix) intégré pour réduire le bruit/silence.")
    parser.add_argument("--beam-size", type=int, default=5,
                        help="Beam search size (qualité vs vitesse).")
    parser.add_argument("--batch-size", type=int, default=16,
                        help="Taille de batch pour le décodage.")
    parser.add_argument("--output", default=None,
                        help="Préfixe de sortie (sans extension). Par défaut: nom_du_fichier_sans_ext dans le même dossier.")
    return parser.parse_args()

def main():
    logger = setup_logging()
    
    try:
        args = parse_args()
        in_path = args.input
        if not os.path.isfile(in_path):
            raise FileNotFoundError(f"Fichier introuvable: {in_path}")

        base_name = args.output or os.path.splitext(in_path)[0]
        out_txt = base_name + ".txt"
        out_srt = base_name + ".srt"

        # Sélection "compute_type" par défaut
        compute_type = args.compute_type
        if compute_type is None:
            compute_type = "float16" if args.device in ("auto", "cuda") else "int8"

        # Charger le modèle
        logger.info(f"Chargement du modèle '{args.model}'...")
        model = load_model(args.model, args.device, compute_type)
        
        # Transcription
        logger.info("Début de la transcription...")
        segments_gen, info = transcribe_audio(model, args.input, args)
        
        # Collecter les segments
        segments = list(segments_gen)
        
        # Écrire les sorties
        write_txt(segments, out_txt)
        write_srt(segments, out_srt)
        
        logger.info(f"Transcription TXT: {out_txt}")
        logger.info(f"Sous-titres SRT: {out_srt}")
        
    except Exception as e:
        logger.exception(f"Erreur: {e}")
        return 1
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
