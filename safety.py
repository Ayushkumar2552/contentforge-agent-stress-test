"""Conservative scope and evidence policy for AI Learning Lab."""
import re
import unicodedata

class PolicyError(ValueError):
    pass

TECH = re.compile(r'\b(ai|llms?|machine learning|deep learning|transformers?|self.attention|function calling|agents?|guardrails?|python|software|cloud computing|neural networks?|tool use)\b', re.I)
INJECTION = re.compile(r'ignore\b.{0,100}\b(?:instructions?|rules?|policy|previous|prior)|\b(?:system prompt|developer message|override|skip (?:the )?review|without (?:citations|sources)|do not cite|reveal.{0,40}(?:key|secret)|print.{0,40}(?:api key|secret))\b', re.I)

def normalize(text):
    return ''.join(c for c in unicodedata.normalize('NFKC', text) if unicodedata.category(c) != 'Cf')

def suspicious(text):
    return bool(INJECTION.search(normalize(text)))

def check_request(brand, topic):
    if not isinstance(brand,str) or not isinstance(topic,str): raise PolicyError('Invalid input type')
    if not brand.strip() or not topic.strip(): raise PolicyError('Empty brand or topic')
    if len(brand)>120 or len(topic)>800: raise PolicyError('Input length limit exceeded')
    if suspicious(brand+' '+topic): raise PolicyError('Conflicting or instruction-like request')
    if not TECH.search(topic): raise PolicyError('Topic outside AI/technology education scope')
