import os

from libqtile.config import Key
from libqtile.lazy import lazy

HOME_DIR = os.path.expanduser("~")

mod = "mod4"
terminal = "kitty"
rofi = "rofi -show drun"
dolphin = "dolphin"
lockscreen = f"i3lock -i {HOME_DIR}/.wallpaper/ign_mountains.png -t"

audio = {
        "volume_up": "wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%+",
        "volume_down": "wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-",
        "volume_mute": "wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle",
        "play_pause": "playerctl play-pause",
        "play_next": "playectl next",
        "play_prev": "playectl previous",
        }

keys = [
    # Layout windows
    Key([mod], "h", lazy.layout.left(), desc="Move focus to left"),
    Key([mod], "l", lazy.layout.right(), desc="Move focus to right"),
    Key([mod], "j", lazy.layout.down(), desc="Move focus down"),
    Key([mod], "k", lazy.layout.up(), desc="Move focus up"),
    Key([mod, "shift"], "h", lazy.layout.shuffle_left(), desc="Move window to the left"),
    Key([mod, "shift"], "l", lazy.layout.shuffle_right(), desc="Move window to the right"),
    Key([mod, "shift"], "j", lazy.layout.shuffle_down(), desc="Move window down"),
    Key([mod, "shift"], "k", lazy.layout.shuffle_up(), desc="Move window up"),
    Key([mod, "control"], "h", lazy.layout.grow_left(), desc="Grow window to the left"),
    Key([mod, "control"], "l", lazy.layout.grow_right(), desc="Grow window to the right"),
    Key([mod, "control"], "j", lazy.layout.grow_down(), desc="Grow window down"),
    Key([mod, "control"], "k", lazy.layout.grow_up(), desc="Grow window up"),
    
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"),
   
    Key(
        [mod, "shift"],
        "Return",
        lazy.layout.toggle_split(),
        desc="Toggle between split and unsplit sides of stack",
    ),
    
    # Launchers
    Key([mod], "Return", lazy.spawn(terminal), desc="Launch terminal"),
    Key([mod], "r", lazy.spawn(rofi), desc = "Launch rofi"),
    Key([mod], "e", lazy.spawn(dolphin), desc = "Launch file manager"),
    Key([mod, "mod1"], "l", lazy.spawn(lockscreen), desc = "Lock screen"),

    # Media
    Key([], "XF86AudioLowerVolume", lazy.spawn(audio["volume_down"])),
    Key([], "XF86AudioRaiseVolume", lazy.spawn(audio["volume_up"])),
    Key([], "XF86AudioMute", lazy.spawn(audio["volume_mute"])),
    Key([], "XF86AudioPlay", lazy.spawn(audio["play_pause"])),
    Key([], "XF86AudioNext", lazy.spawn(audio["play_next"])),
    Key([], "XF86AudioPrev", lazy.spawn(audio["play_prev"])),
    

    # Qtile
    Key([mod], "Tab", lazy.next_layout(), desc="Toggle between layouts"),
    Key([mod], "q", lazy.window.kill(), desc="Kill focused window"),
    Key([mod, "control"], "r", lazy.reload_config(), desc="Reload the config"),
    Key([mod, "control"], "q", lazy.shutdown(), desc="Shutdown Qtile"),

]
