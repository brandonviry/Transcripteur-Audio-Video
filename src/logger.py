import logging


def setup_logging(level=logging.INFO):
    """
    Configure la journalisation globale
    
    Args:
        level: Niveau de log (par défaut INFO)
    """
    logger = logging.getLogger('transcript')
    logger.setLevel(level)
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    if not logger.handlers:
        logger.addHandler(handler)
    return logger
