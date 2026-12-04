"""
Reward Shop Page - Users can spend PyCoins on themes, power-ups, badges, and cosmetic upgrades.
Features a premium grid layout with animated cards, category filters, and purchase confirmation dialogs.
"""

import customtkinter as ctk
from utils.theme import Theme


# ─────────────────────────────────────────────
# REWARD SHOP CATALOG DATA
# ─────────────────────────────────────────────
SHOP_CATEGORIES = ["All", "🎨 Themes", "⚡ Power-Ups", "🏅 Badges", "✨ Cosmetics"]

SHOP_ITEMS = [
    # Themes
    {
        "id": "theme_ocean",
        "name": "Ocean Breeze Theme",
        "description": "A calming blue-teal UI color palette inspired by the deep sea.",
        "category": "🎨 Themes",
        "price": 120,
        "icon": "🌊",
        "rarity": "Rare",
        "rarity_color": "#3B82F6",
    },
    {
        "id": "theme_sunset",
        "name": "Sunset Glow Theme",
        "description": "Warm orange and pink gradient theme for a cozy coding vibe.",
        "category": "🎨 Themes",
        "price": 150,
        "icon": "🌅",
        "rarity": "Epic",
        "rarity_color": "#A855F7",
    },
    {
        "id": "theme_forest",
        "name": "Emerald Forest Theme",
        "description": "Rich green tones that bring nature into your coding environment.",
        "category": "🎨 Themes",
        "price": 100,
        "icon": "🌿",
        "rarity": "Common",
        "rarity_color": "#10B981",
    },
    # Power-Ups
    {
        "id": "powerup_double_xp",
        "name": "Double XP Boost",
        "description": "Earn 2x XP on all activities for the next 24 hours.",
        "category": "⚡ Power-Ups",
        "price": 80,
        "icon": "⚡",
        "rarity": "Rare",
        "rarity_color": "#3B82F6",
    },
    {
        "id": "powerup_streak_shield",
        "name": "Streak Shield",
        "description": "Protects your daily streak from breaking for 3 days.",
        "category": "⚡ Power-Ups",
        "price": 60,
        "icon": "🛡️",
        "rarity": "Common",
        "rarity_color": "#10B981",
    },
    {
        "id": "powerup_hint_pack",
        "name": "Hint Pack (5 Hints)",
        "description": "Get 5 free AI hints for coding challenges and quizzes.",
        "category": "⚡ Power-Ups",
        "price": 50,
        "icon": "💡",
        "rarity": "Common",
        "rarity_color": "#10B981",
    },
    {
        "id": "powerup_quiz_retry",
        "name": "Quiz Retry Token",
        "description": "Retry any failed quiz one extra time without penalty.",
        "category": "⚡ Power-Ups",
        "price": 40,
        "icon": "🔄",
        "rarity": "Common",
        "rarity_color": "#10B981",
    },
    # Badges
    {
        "id": "badge_golden_coder",
        "name": "Golden Coder Badge",
        "description": "A prestigious golden badge displayed on your profile.",
        "category": "🏅 Badges",
        "price": 200,
        "icon": "🥇",
        "rarity": "Legendary",
        "rarity_color": "#F59E0B",
    },
    {
        "id": "badge_night_owl",
        "name": "Night Owl Badge",
        "description": "Show everyone you're a late-night coding warrior.",
        "category": "🏅 Badges",
        "price": 90,
        "icon": "🦉",
        "rarity": "Rare",
        "rarity_color": "#3B82F6",
    },
    {
        "id": "badge_speed_demon",
        "name": "Speed Demon Badge",
        "description": "Awarded to the fastest quiz completers. Pure bragging rights.",
        "category": "🏅 Badges",
        "price": 110,
        "icon": "💨",
        "rarity": "Epic",
        "rarity_color": "#A855F7",
    },
    # Cosmetics
    {
        "id": "cosmetic_custom_title",
        "name": "Custom Profile Title",
        "description": "Unlock the ability to set a custom title under your name.",
        "category": "✨ Cosmetics",
        "price": 180,
        "icon": "✏️",
        "rarity": "Epic",
        "rarity_color": "#A855F7",
    },
    {
        "id": "cosmetic_animated_avatar",
        "name": "Animated Avatar Border",
        "description": "A glowing animated ring around your profile picture.",
        "category": "✨ Cosmetics",
        "price": 250,
        "icon": "💫",
        "rarity": "Legendary",
        "rarity_color": "#F59E0B",
    },
    {
        "id": "cosmetic_confetti",
        "name": "Confetti Celebration",
        "description": "Trigger a confetti burst animation on chapter completion!",
        "category": "✨ Cosmetics",
        "price": 70,
        "icon": "🎉",
        "rarity": "Common",
        "rarity_color": "#10B981",
    },
]


class RewardShopPage(ctk.CTkFrame):
    def __init__(self, parent, controller, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_BG, **kwargs)
        self.controller = controller
        self.active_category = "All"
        self.item_cards = []  # references for filtering

        self._build_ui()

    def _build_ui(self):
        # Main scrollable container
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=20, pady=20)

        user = getattr(self.controller, "current_user", None) or {}
        coins = user.get("coins", 0)

        # ──────────────── HERO SECTION ────────────────
        hero = ctk.CTkFrame(self.scroll, fg_color=Theme.DARK_SURFACE, corner_radius=18,
                            border_width=1, border_color=Theme.ACCENT_GOLD)
        hero.pack(fill="x", pady=(0, 20))

        hero_inner = ctk.CTkFrame(hero, fg_color="transparent")
        hero_inner.pack(fill="x", padx=25, pady=20)

        # Left: Shop Title & Subtitle
        hero_left = ctk.CTkFrame(hero_inner, fg_color="transparent")
        hero_left.pack(side="left", fill="both", expand=True)

        ctk.CTkLabel(hero_left, text="🛒  PyCoins Reward Shop",
                     font=(Theme.FONT_FAMILY, 24, "bold"),
                     text_color=Theme.ACCENT_GOLD).pack(anchor="w")

        ctk.CTkLabel(hero_left, text="Spend your hard-earned PyCoins on exclusive themes, power-ups, badges & cosmetics!",
                     font=Theme.body_font(), text_color=Theme.TEXT_MUTED,
                     wraplength=500, justify="left").pack(anchor="w", pady=(4, 0))

        # Right: Coin Balance Display
        balance_box = ctk.CTkFrame(hero_inner, fg_color=Theme.COINS_BG,
                                   corner_radius=16, border_width=2,
                                   border_color=Theme.ACCENT_GOLD)
        balance_box.pack(side="right", padx=(20, 0))

        bal_inner = ctk.CTkFrame(balance_box, fg_color="transparent")
        bal_inner.pack(padx=20, pady=14)

        ctk.CTkLabel(bal_inner, text="YOUR BALANCE",
                     font=Theme.get_font(10, "bold"),
                     text_color=Theme.TEXT_MUTED).pack(anchor="center")

        self.balance_label = ctk.CTkLabel(
            bal_inner, text=f"🪙 {coins:,}",
            font=(Theme.FONT_FAMILY, 28, "bold"),
            text_color=Theme.ACCENT_GOLD)
        self.balance_label.pack(anchor="center", pady=(2, 0))

        ctk.CTkLabel(bal_inner, text="PyCoins",
                     font=Theme.small_font(),
                     text_color=Theme.TEXT_MUTED).pack(anchor="center")

        # ──────────────── CATEGORY FILTER BAR ────────────────
        filter_bar = ctk.CTkFrame(self.scroll, fg_color="transparent")
        filter_bar.pack(fill="x", pady=(0, 18))

        self.cat_buttons = {}
        for cat in SHOP_CATEGORIES:
            is_active = (cat == self.active_category)
            btn = ctk.CTkButton(
                filter_bar,
                text=cat,
                font=Theme.get_font(12, "bold" if is_active else "normal"),
                fg_color=Theme.PRIMARY if is_active else Theme.DARK_CARD,
                hover_color=Theme.PRIMARY_HOVER if is_active else Theme.DARK_CARD_HOVER,
                text_color=Theme.TEXT_MAIN if is_active else Theme.TEXT_MUTED,
                corner_radius=14,
                height=34,
                command=lambda c=cat: self._filter_category(c)
            )
            btn.pack(side="left", padx=4)
            self.cat_buttons[cat] = btn

        # ──────────────── ITEM GRID ────────────────
        self.grid_frame = ctk.CTkFrame(self.scroll, fg_color="transparent")
        self.grid_frame.pack(fill="x")

        self._render_items()

    def _filter_category(self, category):
        """Switch the active category filter and re-render items."""
        self.active_category = category
        # Update button styles
        for cat, btn in self.cat_buttons.items():
            is_active = (cat == category)
            btn.configure(
                fg_color=Theme.PRIMARY if is_active else Theme.DARK_CARD,
                hover_color=Theme.PRIMARY_HOVER if is_active else Theme.DARK_CARD_HOVER,
                text_color=Theme.TEXT_MAIN if is_active else Theme.TEXT_MUTED,
                font=Theme.get_font(12, "bold" if is_active else "normal")
            )
        self._render_items()

    def _render_items(self):
        """Render item cards in a responsive grid layout."""
        # Clear existing
        for child in self.grid_frame.winfo_children():
            child.destroy()

        self.grid_frame.columnconfigure((0, 1, 2), weight=1)

        # Filter items
        if self.active_category == "All":
            items = SHOP_ITEMS
        else:
            items = [it for it in SHOP_ITEMS if it["category"] == self.active_category]

        # Get owned items from DB
        owned_ids = self._get_owned_items()

        if not items:
            ctk.CTkLabel(self.grid_frame,
                         text="No items in this category yet!",
                         font=Theme.subtitle_font(),
                         text_color=Theme.TEXT_MUTED).grid(row=0, column=0, columnspan=3, pady=40)
            return

        for idx, item in enumerate(items):
            row = idx // 3
            col = idx % 3
            is_owned = item["id"] in owned_ids
            self._create_item_card(self.grid_frame, item, row, col, is_owned)

    def _create_item_card(self, parent, item, row, col, is_owned):
        """Create a single shop item card."""
        user = getattr(self.controller, "current_user", None) or {}
        coins = user.get("coins", 0)
        can_afford = coins >= item["price"]

        # Card Container with rarity-tinted border
        border_color = item["rarity_color"] if not is_owned else Theme.SUCCESS
        card = ctk.CTkFrame(parent, fg_color=Theme.DARK_SURFACE,
                            corner_radius=16, border_width=2,
                            border_color=border_color)
        card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=16, pady=16)

        # Top Row: Icon + Rarity Badge
        top_row = ctk.CTkFrame(inner, fg_color="transparent")
        top_row.pack(fill="x", pady=(0, 8))

        ctk.CTkLabel(top_row, text=item["icon"],
                     font=(Theme.FONT_FAMILY, 32)).pack(side="left")

        rarity_pill = ctk.CTkFrame(top_row, fg_color=item["rarity_color"],
                                   corner_radius=10)
        rarity_pill.pack(side="right")
        ctk.CTkLabel(rarity_pill, text=item["rarity"],
                     font=Theme.get_font(9, "bold"),
                     text_color="#FFFFFF").pack(padx=8, pady=2)

        # Item Name
        ctk.CTkLabel(inner, text=item["name"],
                     font=Theme.subtitle_font(),
                     text_color=Theme.TEXT_MAIN).pack(anchor="w", pady=(0, 4))

        # Category Tag
        ctk.CTkLabel(inner, text=item["category"],
                     font=Theme.get_font(10, "normal"),
                     text_color=Theme.TEXT_MUTED).pack(anchor="w", pady=(0, 6))

        # Description
        ctk.CTkLabel(inner, text=item["description"],
                     font=Theme.small_font(),
                     text_color=Theme.TEXT_MUTED,
                     wraplength=200, justify="left").pack(anchor="w", pady=(0, 12))

        # Price & Action Row
        action_row = ctk.CTkFrame(inner, fg_color="transparent")
        action_row.pack(fill="x")

        # Price display
        ctk.CTkLabel(action_row, text=f"🪙 {item['price']}",
                     font=(Theme.FONT_FAMILY, 16, "bold"),
                     text_color=Theme.ACCENT_GOLD if can_afford else Theme.ERROR).pack(side="left")

        if is_owned:
            # Already owned - show checkmark
            owned_btn = ctk.CTkButton(
                action_row, text="✅ Owned",
                font=Theme.get_font(11, "bold"),
                fg_color=Theme.SUCCESS,
                hover_color=Theme.SUCCESS,
                text_color="#FFFFFF",
                corner_radius=12,
                height=32, width=100,
                state="disabled"
            )
            owned_btn.pack(side="right")
        elif can_afford:
            buy_btn = ctk.CTkButton(
                action_row, text="Buy Now",
                font=Theme.get_font(11, "bold"),
                fg_color=Theme.PRIMARY,
                hover_color=Theme.PRIMARY_HOVER,
                text_color="#FFFFFF",
                corner_radius=12,
                height=32, width=100,
                command=lambda it=item: self._confirm_purchase(it)
            )
            buy_btn.pack(side="right")
        else:
            # Can't afford
            locked_btn = ctk.CTkButton(
                action_row, text="🔒 Not Enough",
                font=Theme.get_font(10, "bold"),
                fg_color=Theme.DARK_CARD,
                hover_color=Theme.DARK_CARD,
                text_color=Theme.TEXT_MUTED,
                corner_radius=12,
                height=32, width=110,
                state="disabled"
            )
            locked_btn.pack(side="right")

    def _confirm_purchase(self, item):
        """Show a purchase confirmation dialog."""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Confirm Purchase")
        dialog.geometry("420x320")
        dialog.resizable(False, False)
        dialog.grab_set()
        dialog.configure(fg_color=Theme.DARK_BG)

        # Center the dialog
        dialog.transient(self.winfo_toplevel())

        content = ctk.CTkFrame(dialog, fg_color=Theme.DARK_SURFACE,
                               corner_radius=18, border_width=1,
                               border_color=Theme.BORDER_GLOW)
        content.pack(fill="both", expand=True, padx=15, pady=15)

        inner = ctk.CTkFrame(content, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=24, pady=24)

        # Header
        ctk.CTkLabel(inner, text="Confirm Purchase",
                     font=(Theme.FONT_FAMILY, 20, "bold"),
                     text_color=Theme.TEXT_MAIN).pack(pady=(0, 16))

        # Item Preview
        ctk.CTkLabel(inner, text=item["icon"],
                     font=(Theme.FONT_FAMILY, 40)).pack()
        ctk.CTkLabel(inner, text=item["name"],
                     font=Theme.subtitle_font(),
                     text_color=Theme.TEXT_MAIN).pack(pady=(6, 4))
        ctk.CTkLabel(inner, text=f"🪙 {item['price']} PyCoins",
                     font=(Theme.FONT_FAMILY, 16, "bold"),
                     text_color=Theme.ACCENT_GOLD).pack(pady=(0, 20))

        # Action Buttons Row
        btn_row = ctk.CTkFrame(inner, fg_color="transparent")
        btn_row.pack(fill="x")

        ctk.CTkButton(
            btn_row, text="Cancel",
            font=Theme.subtitle_font(),
            fg_color=Theme.DARK_CARD,
            hover_color=Theme.DARK_CARD_HOVER,
            text_color=Theme.TEXT_MUTED,
            corner_radius=14, height=40, width=140,
            command=dialog.destroy
        ).pack(side="left", padx=(0, 10), expand=True)

        ctk.CTkButton(
            btn_row, text="✅ Confirm Purchase",
            font=Theme.subtitle_font(),
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            text_color="#FFFFFF",
            corner_radius=14, height=40, width=180,
            command=lambda: self._execute_purchase(item, dialog)
        ).pack(side="right", expand=True)

    def _execute_purchase(self, item, dialog):
        """Deduct coins and register the purchase in the database."""
        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id")

        if not db or not user_id:
            dialog.destroy()
            return

        coins = user.get("coins", 0)
        if coins < item["price"]:
            dialog.destroy()
            if hasattr(self.controller, "show_toast"):
                self.controller.show_toast("❌ Not enough PyCoins!")
            return

        # Deduct coins
        success = db.purchase_reward(user_id, item["id"], item["price"])
        dialog.destroy()

        if success:
            # Refresh user state
            if hasattr(self.controller, "refresh_user_state"):
                self.controller.refresh_user_state()
            if hasattr(self.controller, "show_toast"):
                self.controller.show_toast(f"🎉 Purchased: {item['name']}!")
            # Re-render the shop to update balance & owned status
            self.controller.show_page("reward_shop")
        else:
            if hasattr(self.controller, "show_toast"):
                self.controller.show_toast("❌ Purchase failed. You may already own this item.")

    def _get_owned_items(self):
        """Fetch list of owned reward item IDs from the database."""
        db = getattr(self.controller, "db", None)
        user = getattr(self.controller, "current_user", None) or {}
        user_id = user.get("id")

        if db and user_id and hasattr(db, "get_owned_rewards"):
            return db.get_owned_rewards(user_id)
        return []
