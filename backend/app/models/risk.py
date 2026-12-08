"""Domain constants and metadata for Future Risk Radar 2031."""

from enum import Enum


class CategorySlug(str, Enum):
    DIGITAL_SAFETY = "digital-safety"
    CLIMATE = "climate"
    FUTURE_OF_WORK = "future-of-work"
    HEALTHCARE = "healthcare"
    EDUCATION = "education"
    SMART_CITIES = "smart-cities"


class SeverityLevel(str, Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MODERATE = "Moderate"
    LOW = "Low"


class ConfidenceLevel(str, Enum):
    HIGH = "High"
    MODERATE = "Moderate"
    LOW = "Low"


class EpistemicStage(str, Enum):
    EXISTING_RISK = "existing_risk"
    DEVELOPING_TREND = "developing_trend"
    SPECULATIVE_SCENARIO = "speculative_scenario"


class AudienceType(str, Enum):
    INDIVIDUALS = "individuals"
    STUDENTS = "students"
    BUSINESSES = "businesses"
    EDUCATIONAL_INSTITUTIONS = "educational_institutions"
    URBAN_COMMUNITIES = "urban_communities"


CATEGORIES_META = [
    {
        "slug": CategorySlug.DIGITAL_SAFETY.value,
        "name": "Digital Safety",
        "short_name": "Digital Safety",
        "accent": "cyan",
        "summary": "Synthetic identity abuse, autonomous cyber operations, and verification erosion across digital ecosystems.",
        "radar_angle": 270,
    },
    {
        "slug": CategorySlug.CLIMATE.value,
        "name": "Climate & Environment",
        "short_name": "Climate",
        "accent": "emerald",
        "summary": "Compute-driven energy and water stress, critical mineral supply pressures, and climate-exposed smart infrastructure.",
        "radar_angle": 330,
    },
    {
        "slug": CategorySlug.FUTURE_OF_WORK.value,
        "name": "Future of Work",
        "short_name": "Future of Work",
        "accent": "violet",
        "summary": "Task displacement, accelerated skill half-life, and uneven distribution of automation productivity gains.",
        "radar_angle": 30,
    },
    {
        "slug": CategorySlug.HEALTHCARE.value,
        "name": "Healthcare",
        "short_name": "Healthcare",
        "accent": "rose",
        "summary": "Clinical AI reliability drift, sensitive health data exposure, and unequal access to next-generation diagnostics.",
        "radar_angle": 90,
    },
    {
        "slug": CategorySlug.EDUCATION.value,
        "name": "Education",
        "short_name": "Education",
        "accent": "amber",
        "summary": "Synthetic learning misinformation, cognitive overreliance on automation, and widening AI literacy divides.",
        "radar_angle": 150,
    },
    {
        "slug": CategorySlug.SMART_CITIES.value,
        "name": "Smart Cities",
        "short_name": "Smart City",
        "accent": "sky",
        "summary": "Pervasive urban sensing privacy loss, connected infrastructure fragility, and opaque algorithmic municipal decisions.",
        "radar_angle": 210,
    },
]
