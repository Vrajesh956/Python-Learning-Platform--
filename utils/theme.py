import customtkinter as ctk

THEME_PRESETS = {
    "Dark Theme": {
        "DARK_BG": "#0B0B14",
        "DARK_SURFACE": "#151524",
        "DARK_CARD": "#1E1E30",
        "DARK_CARD_HOVER": "#2A2A44",
        "PRIMARY": "#7C3AED",
        "PRIMARY_HOVER": "#6D28D9",
        "PRIMARY_LIGHT": "#C4B5FD",
        "SECONDARY": "#06B6D4",
        "SECONDARY_HOVER": "#0891B2",
        "TEXT_MAIN": "#F8FAFC",
        "TEXT_MUTED": "#94A3B8",
        "TEXT_DARK": "#0F172A",
        "BORDER_COLOR": "#2D2D45",
        "BORDER_GLOW": "#5B21B6",
        "XP_BG": "#1E1A3A",
        "COINS_BG": "#2A2012",
        "STREAK_BG": "#2B161B",
        "CHAPTERS_BG": "#0F2630",
        "XP_TEXT": "#C4B5FD",
        "COINS_TEXT": "#F59E0B",
        "STREAK_TEXT": "#EF4444",
        "CHAPTERS_TEXT": "#06B6D4",
        "ctk_mode": "Dark"
    },
    "Calm Light Theme": {
        "DARK_BG": "#F1F5F9",
        "DARK_SURFACE": "#FFFFFF",
        "DARK_CARD": "#F8FAFC",
        "DARK_CARD_HOVER": "#E2E8F0",
        "PRIMARY": "#7C3AED",
        "PRIMARY_HOVER": "#6D28D9",
        "PRIMARY_LIGHT": "#6D28D9",
        "SECONDARY": "#0284C7",
        "SECONDARY_HOVER": "#0369A1",
        "TEXT_MAIN": "#0F172A",
        "TEXT_MUTED": "#1E293B",
        "TEXT_DARK": "#F8FAFC",
        "BORDER_COLOR": "#64748B",
        "BORDER_GLOW": "#7C3AED",
        "XP_BG": "#F3E8FF",
        "COINS_BG": "#FEF3C7",
        "STREAK_BG": "#FEE2E2",
        "CHAPTERS_BG": "#E0F2FE",
        "XP_TEXT": "#6D28D9",
        "COINS_TEXT": "#B45309",
        "STREAK_TEXT": "#DC2626",
        "CHAPTERS_TEXT": "#0369A1",
        "ctk_mode": "Light"
    }
}

class Theme:
    current_theme = "Dark Theme"

    # Color Palette - Active Tokens
    DARK_BG = "#0B0B14"         # Canvas background
    DARK_SURFACE = "#151524"    # Elevated surface container
    DARK_CARD = "#1E1E30"       # Card background
    DARK_CARD_HOVER = "#2A2A44" # Card interactive hover

    PRIMARY = "#7C3AED"         # Primary Violet
    PRIMARY_HOVER = "#6D28D9"   # Darker Violet
    PRIMARY_LIGHT = "#C4B5FD"   # Soft Lavender text/badge

    SECONDARY = "#06B6D4"       # Cyber Cyan
    SECONDARY_HOVER = "#0891B2" # Darker Cyan

    ACCENT_PURPLE = "#A855F7"
    ACCENT_BLUE = "#3B82F6"
    ACCENT_CYAN = "#06B6D4"
    ACCENT_GOLD = "#F59E0B"
    ACCENT_PINK = "#EC4899"

    TEXT_MAIN = "#F8FAFC"       # Main text
    TEXT_MUTED = "#94A3B8"      # Muted text
    TEXT_DARK = "#0F172A"

    SUCCESS = "#10B981"         # Emerald Green
    WARNING = "#F59E0B"         # Amber Gold
    ERROR = "#EF4444"           # Coral Red
    INFO = "#3B82F6"            # Royal Blue

    BORDER_COLOR = "#2D2D45"    # Subtle structural border
    BORDER_GLOW = "#5B21B6"     # Glowing accent border

    # Stat Card Tint Tokens
    XP_BG = "#1E1A3A"
    COINS_BG = "#2A2012"
    STREAK_BG = "#2B161B"
    CHAPTERS_BG = "#0F2630"
    XP_TEXT = "#C4B5FD"
    COINS_TEXT = "#F59E0B"
    STREAK_TEXT = "#EF4444"
    CHAPTERS_TEXT = "#06B6D4"

    # Fonts
    FONT_FAMILY = "Segoe UI"

    @classmethod
    def set_theme(cls, theme_name):
        if theme_name in THEME_PRESETS:
            cls.current_theme = theme_name
            tokens = THEME_PRESETS[theme_name]
            for key, val in tokens.items():
                if key != "ctk_mode":
                    setattr(cls, key, val)
            try:
                ctk.set_appearance_mode(tokens["ctk_mode"])
            except Exception as e:
                print("Failed to set CTk appearance mode:", e)

    @classmethod
    def get_font(cls, size=13, weight="normal"):
        return (cls.FONT_FAMILY, size, weight)

    @classmethod
    def header_font(cls):
        return (cls.FONT_FAMILY, 24, "bold")

    @classmethod
    def title_font(cls):
        return (cls.FONT_FAMILY, 18, "bold")

    @classmethod
    def subtitle_font(cls):
        return (cls.FONT_FAMILY, 14, "bold")

    @classmethod
    def body_font(cls):
        return (cls.FONT_FAMILY, 12, "normal")

    @classmethod
    def small_font(cls):
        return (cls.FONT_FAMILY, 10, "normal")



