import re

def normalize_amharic(text):
    """Standardizes Amharic characters and removes noise."""
    text = re.sub('[ሃኅኃሐሓኻ]', 'ሀ', text)
    text = re.sub('[ሑኁዅ]', 'ሁ', text)
    text = re.sub('[ኂሒኺ]', 'ሂ', text)
    text = re.sub('[ኌሔዄ]', 'ሄ', text)
    text = re.sub('[ሕኅ]', 'ህ', text)
    text = re.sub('[ኆሖኾ]', 'ሆ', text)
    text = re.sub('[ሠ]', 'ሰ', text)
    text = re.sub('[ሡ]', 'ሱ', text)
    text = re.sub('[ሢ]', 'ሲ', text)
    text = re.sub('[ሣ]', 'ሳ', text)
    text = re.sub('[ሥ]', 'ስ', text)
    text = re.sub('[ዐዓ]', 'አ', text)
    text = re.sub(r'[፡።፤፤፥፦፧፨፠፣]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text