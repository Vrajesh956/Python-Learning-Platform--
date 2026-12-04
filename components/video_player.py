"""
VLC Video Player component integrated into CustomTkinter with complete controls, speed selector, position memory, and graceful fallback handling.
"""

import os
import sys
import time
import threading
import webbrowser
import tkinter as tk
import customtkinter as ctk
from utils.theme import Theme

# Attempt to locate native VLC binaries (libvlc.dll) on Windows
if sys.platform.startswith("win"):
    vlc_search_dirs = [
        r"C:\Program Files\VideoLAN\VLC",
        r"C:\Program Files (x86)\VideoLAN\VLC",
        os.path.expandvars(r"%LOCALAPPDATA%\Programs\VideoLAN\VLC"),
        os.path.expandvars(r"%PROGRAMFILES%\VideoLAN\VLC"),
        os.path.expandvars(r"%PROGRAMFILES(X86)%\VideoLAN\VLC"),
    ]
    for v_dir in vlc_search_dirs:
        if os.path.exists(os.path.join(v_dir, "libvlc.dll")):
            if hasattr(os, "add_dll_directory"):
                try:
                    os.add_dll_directory(v_dir)
                except Exception:
                    pass
            os.environ["PATH"] = v_dir + os.path.pathsep + os.environ.get("PATH", "")
            break

try:
    import vlc
    HAS_VLC = True
except Exception:
    HAS_VLC = False

class VideoPlayer(ctk.CTkFrame):
    def __init__(self, parent, video_path="", chapter_title="Python Video Lesson", user_id=1, chapter_id=1, db=None, **kwargs):
        super().__init__(parent, fg_color=Theme.DARK_CARD, corner_radius=12, **kwargs)
        self.video_path = video_path
        self.chapter_title = chapter_title
        self.user_id = user_id
        self.chapter_id = chapter_id
        self.db = db

        self.vlc_instance = None
        self.player = None
        self.is_playing = False
        self.duration = 0
        self.is_fullscreen = False

        self._build_ui()
        self._init_vlc()

    def _build_ui(self):
        # 1. Header title bar at top
        self.header = ctk.CTkFrame(self, fg_color="transparent", height=40)
        self.header.pack(side="top", fill="x", padx=15, pady=(10, 5))

        title_lbl = ctk.CTkLabel(
            self.header, 
            text=f"🎬 {self.chapter_title}", 
            font=Theme.subtitle_font(), 
            text_color=Theme.TEXT_MAIN
        )
        title_lbl.pack(side="left")

        # 2. Controls Container pinned at bottom FIRST
        controls = ctk.CTkFrame(self, fg_color="transparent", height=60)
        controls.pack(side="bottom", fill="x", padx=15, pady=(5, 10))

        # 3. Video Display Canvas / Frame fills center space
        self.video_container = ctk.CTkFrame(self, fg_color="#000000", corner_radius=8)
        self.video_container.pack(side="top", fill="both", expand=True, padx=15, pady=5)
        self.video_container.pack_propagate(False)

        # Seek Bar & Time Display
        seek_frame = ctk.CTkFrame(controls, fg_color="transparent")
        seek_frame.pack(fill="x", pady=(0, 5))

        self.time_lbl = ctk.CTkLabel(seek_frame, text="00:00 / 00:00", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        self.time_lbl.pack(side="right", padx=(5, 0))

        self.seek_slider = ctk.CTkSlider(
            seek_frame, 
            from_=0, 
            to=100, 
            command=self._on_seek, 
            button_color=Theme.PRIMARY, 
            progress_color=Theme.PRIMARY
        )
        self.seek_slider.pack(side="left", fill="x", expand=True, padx=(0, 5))
        self.seek_slider.set(0)

        # Buttons row
        btn_row = ctk.CTkFrame(controls, fg_color="transparent")
        btn_row.pack(fill="x")

        # Rewind 10s
        rew_btn = ctk.CTkButton(btn_row, text="⏪ 10s", width=60, height=30, fg_color=Theme.DARK_SURFACE, command=self._rewind)
        rew_btn.pack(side="left", padx=3)

        # Play/Pause
        self.play_btn = ctk.CTkButton(
            btn_row, 
            text="▶ Play", 
            width=80, 
            height=32, 
            fg_color=Theme.PRIMARY, 
            hover_color=Theme.PRIMARY_HOVER,
            command=self.toggle_play
        )
        self.play_btn.pack(side="left", padx=3)

        # Forward 10s
        fwd_btn = ctk.CTkButton(btn_row, text="10s ⏩", width=60, height=30, fg_color=Theme.DARK_SURFACE, command=self._forward)
        fwd_btn.pack(side="left", padx=3)

        # Speed Dropdown
        speed_lbl = ctk.CTkLabel(btn_row, text="Speed:", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        speed_lbl.pack(side="left", padx=(15, 3))

        self.speed_combo = ctk.CTkOptionMenu(
            btn_row, 
            values=["0.5x", "1.0x", "1.25x", "1.5x", "2.0x"], 
            width=70, 
            height=28, 
            command=self._change_speed,
            fg_color=Theme.DARK_SURFACE,
            button_color=Theme.PRIMARY
        )
        self.speed_combo.set("1.0x")
        self.speed_combo.pack(side="left", padx=3)

        # Fullscreen
        fs_btn = ctk.CTkButton(btn_row, text="⛶ Fullscreen", width=90, height=30, fg_color=Theme.DARK_SURFACE, command=self._toggle_fullscreen)
        fs_btn.pack(side="right", padx=3)

        # Volume Slider
        self.vol_lbl = ctk.CTkLabel(btn_row, text="🔊 80%", font=Theme.small_font(), text_color=Theme.TEXT_MUTED)
        self.vol_lbl.pack(side="right", padx=(5, 3))

        self.vol_slider = ctk.CTkSlider(btn_row, from_=0, to=100, width=90, command=self._change_volume)
        self.vol_slider.set(80)
        self.vol_slider.pack(side="right", padx=3)

    def _create_fallback_ui(self, msg=""):
        fb_frame = ctk.CTkFrame(self.video_container, fg_color="#181824", corner_radius=0)
        fb_frame.pack(fill="both", expand=True)

        fb_icon = ctk.CTkLabel(fb_frame, text="📺", font=("Segoe UI", 48))
        fb_icon.pack(pady=(60, 10))

        fb_title = ctk.CTkLabel(
            fb_frame, 
            text=f"Video Lesson: {self.chapter_title}", 
            font=Theme.title_font(), 
            text_color=Theme.PRIMARY_LIGHT
        )
        fb_title.pack(pady=5)

        fb_desc = ctk.CTkLabel(
            fb_frame, 
            text=msg or "Interactive HD Video Stream - Python 3.13 Masterclass", 
            font=Theme.body_font(), 
            text_color=Theme.TEXT_MUTED
        )
        fb_desc.pack(pady=5)

    def _is_url(self) -> bool:
        path = (self.video_path or "").strip().lower()
        return path.startswith("http://") or path.startswith("https://")

    def _open_youtube_link(self):
        if self._is_url():
            webbrowser.open(self.video_path.strip())

    def _copy_video_link(self):
        if self._is_url():
            try:
                self.clipboard_clear()
                self.clipboard_append(self.video_path.strip())
                if hasattr(self, "yt_status_lbl"):
                    self.yt_status_lbl.configure(text="✅ Link copied to clipboard!", text_color=Theme.SUCCESS)
            except Exception:
                pass

    def _create_youtube_ui(self):
        yt_frame = ctk.CTkFrame(self.video_container, fg_color="#181824", corner_radius=0)
        yt_frame.pack(fill="both", expand=True)

        center = ctk.CTkFrame(yt_frame, fg_color="transparent")
        center.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            center,
            text="▶ YOUTUBE VIDEO LESSON",
            font=Theme.get_font(11, "bold"),
            text_color="#FF4E45",
            fg_color="#2A1618",
            corner_radius=12,
            padx=14,
            pady=4
        ).pack(pady=(0, 12))

        ctk.CTkLabel(
            center,
            text=f"Chapter {self.chapter_id}: {self.chapter_title}",
            font=Theme.title_font(),
            text_color=Theme.TEXT_MAIN
        ).pack(pady=(0, 6))

        ctk.CTkLabel(
            center,
            text=self.video_path,
            font=Theme.small_font(),
            text_color=Theme.PRIMARY_LIGHT
        ).pack(pady=(0, 18))

        btn_row = ctk.CTkFrame(center, fg_color="transparent")
        btn_row.pack(pady=(0, 10))

        ctk.CTkButton(
            btn_row,
            text="▶ Watch on YouTube",
            font=Theme.subtitle_font(),
            fg_color=Theme.PRIMARY,
            hover_color=Theme.PRIMARY_HOVER,
            height=42,
            width=200,
            corner_radius=12,
            command=self._open_youtube_link
        ).pack(side="left", padx=6)

        ctk.CTkButton(
            btn_row,
            text="📋 Copy Link",
            font=Theme.get_font(12, "bold"),
            fg_color=Theme.DARK_SURFACE,
            hover_color=Theme.DARK_CARD_HOVER,
            height=42,
            width=130,
            corner_radius=12,
            command=self._copy_video_link
        ).pack(side="left", padx=6)

        self.yt_status_lbl = ctk.CTkLabel(
            center,
            text="Click 'Watch on YouTube' or '▶ Play' below to open the video lesson.",
            font=Theme.small_font(),
            text_color=Theme.TEXT_MUTED
        )
        self.yt_status_lbl.pack(pady=(6, 0))

    def _init_vlc(self):
        if self._is_url():
            self._create_youtube_ui()
            return

        if not HAS_VLC:
            self._create_fallback_ui(
                "💡 Interactive Video UI Active.\nTo enable full video playback, install 64-bit VLC Media Player from https://www.videolan.org/vlc/"
            )
            return

        try:
            self.vlc_instance = vlc.Instance("--no-xlib")
            self.player = self.vlc_instance.media_player_new()

            abs_path = os.path.abspath(self.video_path) if self.video_path else ""
            if abs_path and os.path.exists(abs_path):
                # Create a dedicated native canvas for VLC video rendering
                self.vlc_canvas = tk.Canvas(self.video_container, bg="black", highlightthickness=0)
                self.vlc_canvas.pack(fill="both", expand=True)
                self.vlc_canvas.bind("<Button-1>", lambda e: self.toggle_play())

                # Attach canvas window handle
                win_id = self.vlc_canvas.winfo_id()
                if sys.platform.startswith("win"):
                    self.player.set_hwnd(win_id)
                else:
                    self.player.set_xwindow(win_id)

                media = self.vlc_instance.media_new(abs_path)
                self.player.set_media(media)

                # Restore position from DB if available
                if self.db:
                    prog = self.db.get_chapter_progress(self.user_id, self.chapter_id)
                    pos = prog.get("video_pos", 0.0)
                    if pos > 0:
                        self.player.set_position(pos)
            else:
                self._create_fallback_ui(f"⚠️ Video file not found: assets/videos/{os.path.basename(self.video_path or 'lesson.mp4')}")

            # Start updater thread
            self._start_update_loop()

        except Exception as e:
            self._create_fallback_ui(f"⚠️ VLC Player Status: Interactive Mode ({e})")

    def toggle_play(self):
        if self._is_url():
            self._open_youtube_link()
            return

        self.is_playing = not self.is_playing
        if self.is_playing:
            self.play_btn.configure(text="⏸ Pause")
            if self.player:
                self.player.play()
        else:
            self.play_btn.configure(text="▶ Play")
            if self.player:
                self.player.pause()
                self._save_position()

    def _rewind(self):
        if self.player:
            curr = self.player.get_time()
            self.player.set_time(max(0, curr - 10000))

    def _forward(self):
        if self.player:
            curr = self.player.get_time()
            self.player.set_time(curr + 10000)

    def _on_seek(self, val):
        if self.player:
            self.player.set_position(val / 100.0)

    def _change_speed(self, choice):
        speed_map = {"0.5x": 0.5, "1.0x": 1.0, "1.25x": 1.25, "1.5x": 1.5, "2.0x": 2.0}
        sp = speed_map.get(choice, 1.0)
        if self.player:
            self.player.set_rate(sp)

    def _change_volume(self, val):
        vol = int(val)
        self.vol_lbl.configure(text=f"🔊 {vol}%")
        if self.player:
            self.player.audio_set_volume(vol)

    def _toggle_fullscreen(self):
        # Toggles window fullscreen
        top = self.winfo_toplevel()
        self.is_fullscreen = not self.is_fullscreen
        top.attributes("-fullscreen", self.is_fullscreen)

    def _save_position(self):
        if self.player and self.db:
            pos = self.player.get_position()
            if pos > 0:
                self.db.save_video_position(self.user_id, self.chapter_id, pos)

    def _start_update_loop(self):
        def loop():
            while True:
                time.sleep(0.5)
                if self.player and self.is_playing:
                    pos = self.player.get_position()
                    if pos >= 0:
                        try:
                            self.seek_slider.set(pos * 100)
                            curr_t = self.player.get_time() // 1000
                            dur_t = self.player.get_length() // 1000
                            c_str = f"{curr_t//60:02d}:{curr_t%60:02d}"
                            d_str = f"{dur_t//60:02d}:{dur_t%60:02d}"
                            self.time_lbl.configure(text=f"{c_str} / {d_str}")
                        except Exception:
                            pass
        t = threading.Thread(target=loop, daemon=True)
        t.start()

    def destroy(self):
        self._save_position()
        if self.player:
            self.player.stop()
        super().destroy()
