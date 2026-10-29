"""English identity-cue preprocessing used before MPNet and SiEBERT measurement."""
import re

PATTERNS = ['Europe and Northern America', 'Eastern and South-eastern Asia', 'Central and Southern Asia', 'Latin America and the Caribbean', 'Northern Africa and Western Asia', 'Sub-Saharan Africa', 'Oceania', 'North Africa and the Middle East', 'Southeast Asia', 'South Asian', 'European or North American', 'European or North American cities', 'Latin American and Caribbean', 'back home']

def stripped(text):
    for pattern in PATTERNS:
        text = re.sub(pattern, '', text, flags=re.I)
    return re.sub('\\s+', ' ', text).strip(' ,.-')
