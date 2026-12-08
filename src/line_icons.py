"""Clean line icons that replace the emoji the content files use as icons.

Content keeps its emoji (short, readable in YAML); templates turn them into one consistent
stroke-icon style with the `ico` filter. An unknown emoji falls back to a neutral dot icon,
so a new emoji never breaks a page.
"""
from markupsafe import Markup

# 24x24, stroke = currentColor (Lucide-style shapes)
P = {
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "folder": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "bell": '<path d="M6 16V11a6 6 0 1 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "reply": '<path d="M9 7 4 12l5 5"/><path d="M4 12h10a6 6 0 0 1 6 6v1"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
    "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
    "home": '<path d="m3 11 9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "puzzle": '<path d="M9 4h2a2 2 0 1 1 4 0h3v4a2 2 0 1 1 0 4v6h-5a2 2 0 1 0-4 0H4v-5a2 2 0 1 0 0-4V4z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.3c2.2.7 3.5 2.8 3.5 5.7"/>',
    "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
    "ship": '<path d="M3 17c2 2 4 2 6 0s4-2 6 0 4 2 6 0"/><path d="M5 14 4 9h16l-1 5"/><path d="M8 9V5h8v4M12 2v3"/>',
    "health": '<path d="M6 3v6a4 4 0 0 0 8 0V3"/><path d="M10 13v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>',
    "cart": '<circle cx="9" cy="20" r="1.5"/><circle cx="17" cy="20" r="1.5"/><path d="M3 4h2l2.4 11h10.8L21 8H6.2"/>',
    "megaphone": '<path d="M3 10v4h3l8 5V5L6 10z"/><path d="M18 9a4 4 0 0 1 0 6"/>',
    "wrench": '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 8-8M14.7 6.3 17 4l3 3-2.3 2.3M10 18l-5 3-2-2 3-5"/>',
    "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9 17h6"/>',
    "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M20 20a4 4 0 0 1-4 2h-2"/>',
    "card": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
    "game": '<rect x="2" y="7" width="20" height="11" rx="4"/><path d="M7 11v3M5.5 12.5h3M15 12h.01M18 13h.01"/>',
    "thread": '<path d="M16.5 11.5c-.3-3-2-4.5-4.5-4.5-2.8 0-4.5 2-4.5 5s1.7 5 4.5 5c2 0 3.5-1 3.8-2.8.2-1.5-.6-2.7-2.3-2.7-1.6 0-2.5 1-2.5 2.2"/><path d="M16.5 11.5c2 .8 3.5 2.6 3.5 4.8 0 3-3 5.7-8 5.7-5.5 0-9-3.8-9-10S6.5 2 12 2c4.5 0 7.5 2.3 8.5 6"/>',
    "sparkle": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M18.5 15l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
    "scale": '<path d="M12 3v18M5 21h14M7 7h10M7 7l-3 7a3 3 0 0 0 6 0zM17 7l-3 7a3 3 0 0 0 6 0z"/>',
    "repeat": '<path d="M17 2l3 3-3 3"/><path d="M4 11V9a4 4 0 0 1 4-4h12M7 22l-3-3 3-3"/><path d="M20 13v2a4 4 0 0 1-4 4H4"/>',
    "book": '<path d="M4 4h6a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4z"/><path d="M20 4h-6a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h7z"/>',
    "offline": '<path d="M2 2l20 20"/><path d="M8.5 16.4a5 5 0 0 1 7 0M5 12.9a10 10 0 0 1 4-2.4M19 12.9a10 10 0 0 0-2.4-1.7M2 8.8a15 15 0 0 1 4.2-2.6M22 8.8A15 15 0 0 0 10.7 5M12 20h.01"/>',
    "infinity": '<path d="M12 12c-2-2.7-4-4-6-4a4 4 0 0 0 0 8c2 0 4-1.3 6-4zm0 0c2 2.7 4 4 6 4a4 4 0 0 0 0-8c-2 0-4 1.3-6 4z"/>',
    "coins": '<circle cx="9" cy="9" r="6"/><path d="M18.1 10.4A6 6 0 1 1 10.4 18.1"/><path d="M9 6v6M7 8h3a1 1 0 0 1 0 2H8a1 1 0 0 0 0 2h3"/>',
    "store": '<path d="M3 9l2-5h14l2 5"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v8h14v-8M10 20v-5h4v5"/>',
    "download": '<path d="M12 3v12M7 10l5 5 5-5M4 20h16"/>',
    "hash": '<path d="M4 9h16M4 15h16M10 3 8 21M16 3l-2 18"/>',
    "tag": '<path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    "sleep": '<path d="M4 4h6l-6 7h6M14 12h6l-6 8h6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "timer": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2 2M9 2h6"/>',
    "speak": '<path d="M4 5h11v8H8l-4 3z"/><path d="M18 9h2v8l-3-2h-6v-2"/>',
    "receipt": '<path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    "lang": '<path d="M4 5h8M8 3v2M6 5c0 4 2 7 5 8M10 5c0 4-2.5 7-6 9"/><path d="M13 21l4-10 4 10M14.5 18h5"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "doc": '<path d="M6 2h8l5 5v15H6z"/><path d="M14 2v5h5M9 13h7M9 17h7"/>',
    "gift": '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8c-2-4-6-4-6-1.5S10 8 12 8zm0 0c2-4 6-4 6-1.5S14 8 12 8z"/>',
    "pin": '<path d="M12 21s-7-6-7-12a7 7 0 0 1 14 0c0 6-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
    "dot": '<circle cx="12" cy="12" r="4"/>',
}

E = {
    "🌐": "globe", "🌍": "globe", "🌏": "globe", "🌎": "globe", "🗂": "folder", "🔔": "bell", "🎤": "mic",
    "💬": "chat", "⚡": "bolt", "🛡": "shield", "🛡️": "shield", "↩": "reply", "🔒": "lock", "🖼": "image",
    "✈️": "plane", "✈": "plane", "🏠": "home", "🧩": "puzzle", "👥": "users", "📱": "phone", "🚢": "ship",
    "🩺": "health", "🛒": "cart", "📣": "megaphone", "🩹": "wrench", "🏆": "trophy", "📷": "camera",
    "📸": "camera", "🎧": "headset", "💳": "card", "🎮": "game", "🧵": "thread", "✨": "sparkle",
    "⚖️": "scale", "⚖": "scale", "🔁": "repeat", "📘": "book", "📴": "offline", "♾️": "infinity",
    "♾": "infinity", "💸": "coins", "🏪": "store", "⬇️": "download", "⬇": "download", "🔢": "hash",
    "🏷": "tag", "💤": "sleep", "🕐": "clock", "⏱": "timer", "🗣": "speak", "🧾": "receipt", "🀄": "lang",
    "🧭": "compass", "📄": "doc", "🎁": "gift", "💻": "laptop", "🕌": "pin", "🌴": "pin", "🏰": "pin",
}


def svg(name, cls="li"):
    return Markup(f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{P.get(name, P["dot"])}</svg>')


def ico(value):
    """emoji (as written in the content) -> line icon; anything that is not a known emoji passes through"""
    v = (value or "").strip()
    if v in E:
        return svg(E[v])
    if v in P:
        return svg(v)
    return svg("dot") if v and not v.isascii() else v


def lead_ico(text):
    """'⚡ Quick replies' -> icon + 'Quick replies' (for chips whose text starts with an emoji)"""
    t = (text or "").strip()
    first, _, rest = t.partition(" ")
    if first in E and rest:
        return Markup(svg(E[first])) + Markup("<span>") + rest + Markup("</span>")
    return t
