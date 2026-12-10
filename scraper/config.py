"""Configuración del monitor: qué buscar y cómo filtrarlo.

Las palabras clave son expresiones regulares que se buscan al inicio de una palabra
(por ejemplo "asesin" encuentra "asesinato"). Use r"palabra\b" para exigir la palabra completa.

Edite estas listas para ajustar la búsqueda. No hace falta tocar el resto del código.
"""

# Ediciones de Google News por idioma: (hl, gl, ceid)
EDITIONS = {
    "es": ("es-419", "CR", "CR:es-419"),
    "en": ("en-US", "US", "US:en"),
    "de": ("de", "DE", "DE:de"),
}

# Búsquedas: (categoría, idioma, consulta)
QUERIES = [
    # Buenas noticias
    ("felices", "es", "Costa Rica buenas noticias"),
    ("felices", "es", "costarricense logra premio"),
    ("felices", "es", "Costa Rica reconocimiento internacional"),
    ("felices", "es", "Costa Rica rescate fauna liberación"),
    ("felices", "es", "Costa Rica récord turismo"),
    ("felices", "es", "estudiantes costarricenses ganan"),
    ("felices", "en", "Costa Rica conservation success"),
    ("felices", "en", "Costa Rica award"),
    ("felices", "en", "Costa Rica wildlife rescue"),
    ("felices", "de", "Costa Rica Naturschutz Erfolg"),
    ("felices", "de", "Costa Rica Auszeichnung"),
    # Inteligencia artificial y tecnología
    ("ia", "es", "inteligencia artificial Costa Rica"),
    ("ia", "es", "IA Costa Rica empresa"),
    ("ia", "es", "Costa Rica tecnología innovación startup"),
    ("ia", "es", "Costa Rica semiconductores"),
    ("ia", "en", "Costa Rica artificial intelligence"),
    ("ia", "en", "Costa Rica AI"),
    ("ia", "en", "Costa Rica tech startup"),
    ("ia", "de", "Costa Rica künstliche Intelligenz"),
]

# La noticia debe mencionar a Costa Rica (título o resumen)
MUST_MENTION = [
    "costa rica", "costarricense", "costa-rica", "costa rican", "costaricanisch",
    r"tico\b", r"tica\b", r"ticos\b", "san josé", "guanacaste", "puntarenas", "limón", "alajuela",
    "heredia", "cartago",
]

# Palabras que descartan una noticia en la categoría "felices"
NEGATIVE = [
    # es
    "homicidio", "asesin", "muert", "fallec", "crimen", "narco", "balacera", "sicari",
    "robo", "asalto", "accidente", "tragedia", "víctima", "detenid", "captura", "cárcel",
    "violencia", "estafa", "incendio", "inundación", "huelga", "crisis", "denuncia",
    "insegur", "inflación", "alza", "encarec", "desempleo", "pobreza", "deuda", "alerta",
    "peligro", "riesgo", "preocup", "caída", "pierde", "cierre", "despid", "niega", "rechaz",
    "condena", "critica", "sismo", "temblor", "malaria", "dengue", "droga", "cargamento", "intercept",
    # en
    "murder", "killed", "death", r"dead\b", "crime", "drug", "arrest", "shooting", "violence",
    "scam", "fraud", "accident", "tragedy", "victim", "prison",
    "insecur", "inflation", "warning", "danger", "risk", "layoff", "crisis", "decline",
    "deni", "detain", "stranded", "limbo", "falls from", "hit by", "die-off", "earthquake",
    # de
    r"mord\b", "ermord", "getötet", r"tod\b", r"tote\b", "verbrechen", "drogen", "festnahme", "gewalt", "unfall",
]

# Temas que por sí solos cuentan como buena noticia (si no hay palabras negativas)
GOOD_TOPICS = {"Naturaleza", "Educación", "Deporte", "Cultura", "Ciencia", "Energía limpia"}

# Palabras que hacen "buena" una noticia y suben su prioridad
POSITIVE = [
    "premio", "gana", "logr", "récord", "reconoc", "celebr", "rescat", "liber", "inaugur",
    "primer", "éxito", "orgullo", "beca", "medalla", "campeón", "mejor", "nuev", "impuls", "patrimonio", "defiende", "título", "estren",
    "award", "wins", "winning", r"won\b", "medal", "record", "success", "first", "celebrat", "rescue", "proud", "heritage", "best",
    "auszeichnung", "erfolg", "preis", "gewinnt", "rekord",
]

# Temas: palabra clave -> etiqueta
TOPICS = {
    "inteligencia artificial": "IA", "artificial intelligence": "IA", "künstliche intelligenz": "IA",
    r"ia\b": "IA", r"ai\b": "IA", "chatgpt": "IA", "machine learning": "IA",
    "startup": "Emprendimiento", "emprend": "Emprendimiento",
    "semiconduct": "Semiconductores", "chip": "Semiconductores",
    "turis": "Turismo", "touris": "Turismo",
    "fauna": "Naturaleza", "wildlife": "Naturaleza", "tortuga": "Naturaleza", "turtle": "Naturaleza",
    "parque nacional": "Naturaleza", "conserv": "Naturaleza", "naturschutz": "Naturaleza",
    "bosque": "Naturaleza", "rainforest": "Naturaleza", "ballena": "Naturaleza", "whale": "Naturaleza",
    "perezoso": "Naturaleza", "sloth": "Naturaleza", "playa": "Naturaleza", "beach": "Naturaleza",
    "estudiant": "Educación", "universidad": "Educación", "beca": "Educación", "student": "Educación",
    "deport": "Deporte", "medalla": "Deporte", "boxeo": "Deporte", "medal": "Deporte", "fútbol": "Deporte", "surf": "Deporte",
    "ciencia": "Ciencia", "científic": "Ciencia", "science": "Ciencia", "research": "Ciencia",
    "renovable": "Energía limpia", "renewable": "Energía limpia", "carbono": "Energía limpia",
    "cultura": "Cultura", "música": "Cultura", "película": "Cultura", "cine": "Cultura", "film": "Cultura", r"arte\b": "Cultura",
}

MAX_ITEMS = 1500       # cuántos elementos guardar como máximo
MAX_PER_QUERY = 15     # resultados por búsqueda en cada corrida
