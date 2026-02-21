"""
Test Resume Parser
"""
import pytest
from ml_engine.preprocessing.text_preprocessor import ResumeParser

def test_extract_skills():
    parser = ResumeParser()
    text = "I have experience with Python, Java, and Machine Learning"
    skills = parser.extract_skills(text)
    assert 'python' in skills
    assert 'java' in skills
