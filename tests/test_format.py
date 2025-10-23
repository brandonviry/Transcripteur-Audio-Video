import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import logging
from unittest.mock import MagicMock, patch
from src.formatter import format_timestamp, write_txt, write_srt
from src.transcriber import load_model, transcribe_audio
from src.logger import setup_logging


def test_format_timestamp_standard():
    """Teste des valeurs standard"""
    assert format_timestamp(0) == "00:00:00,000"
    assert format_timestamp(3661.5) == "01:01:01,500"
    assert format_timestamp(45296.789) == "12:34:56,789"


def test_format_timestamp_negative():
    """Teste des valeurs négatives (doivent être traitées comme 0)"""
    assert format_timestamp(-5.5) == "00:00:00,000"


def test_format_timestamp_none():
    """Teste la valeur None (doit être traitée comme 0)"""
    assert format_timestamp(None) == "00:00:00,000"


def test_format_timestamp_float_precision():
    """Teste la précision des flottants"""
    assert format_timestamp(123.456789) == "00:02:03,457"  # Arrondi correct


def test_setup_logging(caplog):
    logger = setup_logging(level=logging.DEBUG)
    with caplog.at_level(logging.DEBUG):
        logger.debug('test message')
    assert 'test message' in caplog.text
