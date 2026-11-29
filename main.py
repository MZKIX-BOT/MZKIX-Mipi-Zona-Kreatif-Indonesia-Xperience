# ============================================================================
# MZKIX BOT V3 - FULL SETTING DARI DISCORD - 1000+ LINES
# Dibuat untuk MZKIX - Mipi Zone Kreatif Indonesia Xperience
# CARA PAKE: Copy semua kode ini ke main.py -> Deploy -> Ketik /setup-settings
# Setelah itu SEMUA settingan bisa diganti dari Discord, ga perlu buka GitHub lagi
# ============================================================================
import discord
from discord.ext import commands
import os
import random
import io
import json
import aiohttp
from datetime import datetime, timedelta
from PIL import Image, ImageDraw, ImageFont

# ============================================================================
# BAGIAN 1 - CONFIG AWAL (Hanya diisi sekali, sisanya edit dari Discord)
# ============================================================================
TOKEN = os.getenv("DISCORD_TOKEN")

# --- Channel ID Awal ---
WELCOME_ID = 1576374365602316428
GOODBYE_ID = 1576397641586180189
VERIFIKASI_ID = 1576391994849231009
ROLE_ID = 1576392129809227876
PRICELIST_ID = 1576393187923071187
TICKET_ID = 1576393280751407245
LOGS_ID = 1576401643644133447
SULTAN_ID = 1576393755638890547
REPUTATION_ID = 1576400985868337255
VOUCH_ID = 1576401040511737866
CONTROL_PANEL_ID = 1576373795147751487
RULES_ID = 1576373795147751484
PAMER_AVA_ID = 1576398755815620619
SETTINGS_ID = 1576373795147751487

# --- Foto & QR ---
BASE = "https://raw.githubusercontent.com/MZKIX-BOT/MZKIX-Mipi-Zona-Kreatif-Indonesia-Xperience/main"
BANNER_MAIN = f"{BASE}/54eb829f-6794-d247-0fa5-f0c2de4be979.jpeg"
BANNER_PRICELIST = f"{BASE}/08d9166f-779e-b071-23fb-3017b01708d0.jpeg"
BANNER_ROBUX = BANNER_MAIN
BANNER_JASA = BANNER_MAIN
BANNER_TICKET = BANNER_MAIN
BANNER_WELCOME = BANNER_MAIN
QRIS_MZKIX = f"{BASE}/1A2FDE5E-6E56-4B63-A4CE-4769CF7F349F.png"
WELCOME_FILE = "ea117e8a-8899-d959-9175-fab3fd7299c2.jpeg"
GOODBYE_FILE = "63ad606a-97dc-08fa-6144-1ef222a295fc.jpeg"

# ============================================================================
# BAGIAN 2 - DATABASE SETTINGS (Disimpan di settings.json, bisa diedit dari DC)
# ============================================================================
SETTINGS_FILE = "settings.json"
DATA_FILE = "data.json"

DEFAULT_SETTINGS = {
    # --- Fitur ON/OFF ---
    "welcome_on": True,
    "goodbye_on": True,
    "ticket_on": True,
    "verif_on": True,
    "role_on": True,
    "pricelist_on": True,
    "vouch_on": True,
    "testi_on": True,
    "sultan_on": True,
    "pamer_ava_on": True,
    "vouch_react": True,
    "pamer_ava_react": True,
    "maintenance": False,
    "maintenance_msg": "Bot lagi maintenance, coba lagi nanti ya!",
    # --- Bot Info ---
    "bot_name": "MZKIX • Mipi Zone Kreatif Indonesia • Xperience",
    "bot_status": "MZKIX • Aman • Cepat • Terpercaya",
    "bot_footer": "MZKIX • Aman • Cepat • Terpercaya",
    "bot_color": "0x2B1A4D",
    "bot_color_pricelist": "0xFFD700",
    "bot_color_ticket": "0x00AAFF",
    "bot_color_welcome": "0x2B1A4D",
    "bot_color_vouch": "0x2B1A4D",
    "bot_prefix": "!",
    # --- Banner & Gambar ---
    "banner_main": BANNER_MAIN,
    "banner_pricelist": BANNER_PRICELIST,
    "banner_robux": BANNER_MAIN,
    "banner_jasa": BANNER_MAIN,
    "banner_ticket": BANNER_MAIN,
    "banner_welcome": BANNER_MAIN,
    "qris": QRIS_MZKIX,
    "welcome_file": WELCOME_FILE,
    "goodbye_file": GOODBYE_FILE,
    # --- Channel ID (Bisa diganti dari DC) ---
    "ch_welcome": WELCOME_ID,
    "ch_goodbye": GOODBYE_ID,
    "ch_verifikasi": VERIFIKASI_ID,
    "ch_role": ROLE_ID,
    "ch_pricelist": PRICELIST_ID,
    "ch_ticket": TICKET_ID,
    "ch_logs": LOGS_ID,
    "ch_sultan": SULTAN_ID,
    "ch_reputation": REPUTATION_ID,
    "ch_vouch": VOUCH_ID,
    "ch_control": CONTROL_PANEL_ID,
    "ch_rules": RULES_ID,
    "ch_pamer_ava": PAMER_AVA_ID,
    "ch_settings": SETTINGS_ID,
    # --- Teks Welcome ---
    "welcome_title": "SELAMAT DATANG DI MZKIX",
    "welcome_hello": "HALO, SELAMAT DATANG!",
    "welcome_desc": "Selamat datang di MZKIX! Tempat nya beli ROBUX murah, aman, cepat & terpercaya! Sekaligus tempat nya jasa Discord & Roblox terlengkap!",
    "welcome_footer": "MZKIX • Kamu member ke-{count} • Aman • Cepat • Terpercaya",
    # --- Teks Goodbye ---
    "goodbye_title": "SAMPAI JUMPA!",
    "goodbye_desc": "Terima kasih sudah mampir! Semoga sukses di luar sana! Pintu MZKIX selalu terbuka buat kamu balik lagi!",
    # --- Teks Verifikasi ---
    "verif_title": "VERIFIKASI MZKIX",
    "verif_desc": "Untuk bisa lihat semua channel & order, kamu harus verifikasi dulu! Klik tombol di bawah!",
    "verif_role_name": "Member",
    # --- Teks Role ---
    "role_title": "AMBIL ROLE MZKIX",
    "role_desc": "Pilih Role Sesuai Kebutuhan Kamu! Klik tombol di bawah! Klik lagi untuk hapus role!",
    # --- Teks Ticket ---
    "ticket_title": "OPEN TICKET • MZKIX",
    "ticket_desc": "Mau Order 12 Jualan MZKIX? Gampang Banget! Klik Buka Ticket di bawah!",
    "ticket_format": "Produk: (Cth: Robux Visend 500 R$) | Nominal: | Metode Bayar: QRIS/DANA/OVO | Username Roblox: ",
    "ticket_welcome": "Terima kasih sudah buka ticket di MZKIX! Admin akan segera merespon!",
    # --- Teks Pamer Ava ---
    "pamer_title": "PAMER AVA • MZKIX",
    "pamer_desc": "Pamerin Avatar / Foto Profil Terkeren Lu! Punya ava anime keren? Pamerin disini!",
    "pamer_rules": "Boleh ava anime / game / aesthetic | No foto vulgar / 18+ / gore | No foto orang lain tanpa izin | No spam",
    # --- Teks Vouch & Testi ---
    "vouch_title": "Vouch MZKIX",
    "testi_title": "PESANAN SELESAI",
    "sultan_title": "TOP SULTAN MZKIX",
    # --- Harga 12 Jualan (Bisa diganti dari DC) ---
    "harga_visend_100": 15000,
    "harga_visend_500": 70000,
    "harga_visend_1000": 135000,
    "harga_vilog_100": 13000,
    "harga_vilog_500": 60000,
    "harga_vilog_1000": 115000,
    "harga_roblox_plus_1": 25000,
    "harga_roblox_plus_3": 65000,
    "harga_akun_polos": 10000,
    "harga_rekber_fee": 5,
    "harga_rekber_min": 5000,
    "harga_bot_simple": 30000,
    "harga_bot_full": 100000,
    "harga_setup_basic": 25000,
    "harga_setup_full": 75000,
    "harga_perbaiki_server": 20000,
    "harga_perbaiki_coding": 15000,
    "harga_logo": 15000,
    "harga_banner": 25000,
    "harga_branding": 50000,
    "harga_hosting_1": 30000,
    "harga_hosting_3": 80000,
    # --- Lainnya ---
    "welcome_card_text": "WELCOME",
    "goodbye_card_text": "GOODBYE",
    "welcome_card_color": "255,45,45",
    "auto_delete_ticket": 5,
    "max_ticket_per_user": 1,
    "sultan_min": 0,
}

def load_settings():
    try:
        with open(SETTINGS_FILE, "r") as f:
            data = json.load(f)
            merged = DEFAULT_SETTINGS.copy()
            merged.update(data)
            return merged
    except:
        return DEFAULT_SETTINGS.copy()

def save_settings():
    with open(SETTINGS_FILE, "w") as f:
        json.dump(BOT_SETTINGS, f, indent=2)

BOT_SETTINGS = load_settings()

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {"testi": 86, "vouch": 49, "sultan": {}}

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump({"testi": testi_counter, "vouch": vouch_counter, "sultan": sultan_data}, f)

_data = load_data()
testi_counter = _data.get("testi", 86)
vouch_counter = _data.get("vouch", 49)
sultan_data = {int(k): v for k, v in _data.get("sultan", {}).items()}

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=lambda b, m: BOT_SETTINGS.get("bot_prefix", "!"), intents=intents)

# Helper untuk ambil channel dari settings
def get_ch(key):
    return bot.get_channel(BOT_SETTINGS.get(key, 0))

def get_color(key="bot_color"):
    try:
        return int(BOT_SETTINGS.get(key, "0x2B1A4D"), 16)
    except:
        return 0x2B1A4D

def get_banner(key="banner_main"):
    return BOT_SETTINGS.get(key, BANNER_MAIN)

def fmt_rp(n):
    try:
        return f"{int(n):,}".replace(",", ".")
    except:
        return str(n)

def on_off(v):
    return "🟢 ON" if v else "🔴 OFF"

def mzkix_embed(title, desc, color=None):
    if color is None:
        color = get_color("bot_color")
    e = discord.Embed(title=title, description=desc, color=color)
    avatar = bot.user.display_avatar.url if bot.user else None
    e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    e.set_footer(text=BOT_SETTINGS.get("bot_footer", "MZKIX"))
    return e

PANEL_CONFIG = {
    "welcome": {"channel": "ch_welcome", "title": "Welcome MZKIX", "desc": "Selamat datang di MZKIX!"},
    "goodbye": {"channel": "ch_goodbye", "title": "Goodbye MZKIX", "desc": "Sampai jumpa lagi!"},
    "verifikasi": {"channel": "ch_verifikasi", "title": "Verifikasi", "desc": "Klik untuk verifikasi"},
    "role": {"channel": "ch_role", "title": "Ambil Role", "desc": "Pilih role kamu"},
    "pricelist": {"channel": "ch_pricelist", "title": "Pricelist", "desc": "Daftar harga MZKIX"},
    "ticket": {"channel": "ch_ticket", "title": "Open Ticket", "desc": "Buka ticket untuk order"},
    "logs": {"channel": "ch_logs", "title": "Ticket Logs", "desc": "Log ticket"},
    "sultan": {"channel": "ch_sultan", "title": "Top Sultan", "desc": "Leaderboard sultan"},
    "reputation": {"channel": "ch_reputation", "title": "Reputation", "desc": "Bukti transaksi"},
    "vouch": {"channel": "ch_vouch", "title": "Vouch", "desc": "Review buyer"},
    "pamer-ava": {"channel": "ch_pamer_ava", "title": "Pamer Ava", "desc": "Pamer avatar kamu!"},
    "settings": {"channel": "ch_settings", "title": "Setting Bot", "desc": "Setting bot modern"},
}

@bot.event
async def on_ready():
    print(f"✅ Bot online: {bot.user}")
    await bot.change_presence(activity=discord.Game(name=BOT_SETTINGS.get("bot_status", "MZKIX")))
    try:
        synced = await bot.tree.sync()
        print(f"✅ Synced {len(synced)} commands")
    except Exception as e:
        print(e)

# ============================================================================
# BAGIAN 3 - WELCOME & GOODBYE CARD (Gambar)
# ============================================================================
async def buat_welcome_card(member):
    try:
        bg = Image.open(BOT_SETTINGS.get("welcome_file", WELCOME_FILE)).convert("RGBA")
        bg = bg.resize((1000, 400))
    except:
        bg = Image.new("RGBA", (1000, 400), (43, 26, 77, 255))
    overlay = Image.new("RGBA", (1000, 400), (0, 0, 0, 80))
    bg = Image.alpha_composite(bg, overlay)
    async with aiohttp.ClientSession() as session:
        async with session.get(str(member.display_avatar.url)) as resp:
            data = await resp.read()
    avatar = Image.open(io.BytesIO(data)).convert("RGBA").resize((220, 220))
    mask = Image.new("L", (220, 220), 0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.ellipse((0, 0, 220, 220), fill=255)
    draw_bg = ImageDraw.Draw(bg)
    draw_bg.ellipse((390, 30, 610, 250), fill=(255, 255, 255, 255))
    bg.paste(avatar, (390, 30), mask)
    draw = ImageDraw.Draw(bg)
    try:
        font_welcome = ImageFont.truetype("arialbd.ttf", 70)
        font_nama = ImageFont.truetype("arialbd.ttf", 45)
    except:
        font_welcome = ImageFont.load_default()
        font_nama = ImageFont.load_default()
    def center_text(text, y, font, fill):
        bbox = draw.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        draw.text(((1000 - w) / 2, y), text, font=font, fill=fill)
    try:
        r, g, b = [int(x) for x in BOT_SETTINGS.get("welcome_card_color", "255,45,45").split(",")]
    except:
        r, g, b = 255, 45, 45
    center_text(BOT_SETTINGS.get("welcome_card_text", "WELCOME"), 260, font_welcome, (r, g, b, 255))
    center_text(member.name.upper(), 330, font_nama, (255, 255, 255, 255))
    buf = io.BytesIO()
    bg.convert("RGB").save(buf, format="PNG")
    buf.seek(0)
    return discord.File(buf, filename="welcome_mzkix.png")

async def buat_goodbye_card(member):
    try:
        bg = Image.open(BOT_SETTINGS.get("goodbye_file", GOODBYE_FILE)).convert("RGBA")
        bg = bg.resize((1000, 400))
    except:
        bg = Image.new("RGBA", (1000, 400), (43, 26, 77, 255))
    overlay = Image.new("RGBA", (1000, 400), (0, 0, 0, 80))
    bg = Image.alpha_composite(bg, overlay)
    async with aiohttp.ClientSession() as session:
        async with session.get(str(member.display_avatar.url)) as resp:
            data = await resp.read()
    avatar = Image.open(io.BytesIO(data)).convert("RGBA").resize((220, 220))
    mask = Image.new("L", (220, 220), 0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.ellipse((0, 0, 220, 220), fill=255)
    draw_bg = ImageDraw.Draw(bg)
    draw_bg.ellipse((390, 30, 610, 250), fill=(255, 255, 255, 255))
    bg.paste(avatar, (390, 30), mask)
    draw = ImageDraw.Draw(bg)
    try:
        font1 = ImageFont.truetype("arialbd.ttf", 70)
        font2 = ImageFont.truetype("arialbd.ttf", 45)
    except:
        font1 = ImageFont.load_default()
        font2 = ImageFont.load_default()
    def center_text(text, y, font, fill):
        bbox = draw.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        draw.text(((1000 - w) / 2, y), text, font=font, fill=fill)
    center_text(BOT_SETTINGS.get("goodbye_card_text", "GOODBYE"), 260, font1, (255, 45, 45, 255))
    center_text(member.name.upper(), 330, font2, (255, 255, 255, 255))
    buf = io.BytesIO()
    bg.convert("RGB").save(buf, format="PNG")
    buf.seek(0)
    return discord.File(buf, filename="goodbye_mzkix.png")

@bot.event
async def on_member_join(member):
    if BOT_SETTINGS.get("maintenance", False):
        return
    if not BOT_SETTINGS.get("welcome_on", True):
        return
    ch = get_ch("ch_welcome")
    if not ch:
        return
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(color=get_color("bot_color_welcome"))
    e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    e.description = (
        f"👋 **{BOT_SETTINGS.get('welcome_title','SELAMAT DATANG DI MZKIX')}**\n\n"
        f"────────────────────────\n\n"
        f"**{BOT_SETTINGS.get('welcome_hello','HALO, SELAMAT DATANG!')}**\n\n"
        f"────────────────────────\n\n"
        f"Halo {member.mention} !\n"
        f"{BOT_SETTINGS.get('welcome_desc','Selamat datang di MZKIX!')}\n\n"
        f"────────────────────────\n\n"
        f"**APA AJA YANG DIJUAL DI MZKIX?**\n\n"
        f"💎 Robux Visend\n💎 Robux Vilog\n👑 Roblox Plus\n🎩 Item Limited / 8 Bit\n👾 Jual Beli Akun Roblox\n📦 Rekber / Rekbar Aman\n🤖 Jasa Buat Bot DC\n🖥️ Jasa Setup Server DC\n🛠️ Jasa Perbaiki Server DC\n💻 Jasa Perbaiki Codingan\n🎨 Jasa Desain / Logo / Banner\n🖥️ Jasa Hosting Bot 24 Jam\n\n"
        f"────────────────────────\n\n"
        f"**MULAI DARI SINI**\n\n"
        f"────────────────────────\n\n"
        f"✅ Verifikasi dulu di <#{BOT_SETTINGS.get('ch_verifikasi')}>\n"
        f"📋 Cek harga di <#{BOT_SETTINGS.get('ch_pricelist')}>\n"
        f"🎫 Mau order? Ke <#{BOT_SETTINGS.get('ch_ticket')}>\n"
        f"💎 Testimoni asli di <#{BOT_SETTINGS.get('ch_vouch')}>\n"
        f"⭐ Cek reputasi di <#{BOT_SETTINGS.get('ch_reputation')}>\n"
        f"👑 Liat sultan nya di <#{BOT_SETTINGS.get('ch_sultan')}>\n"
        f"✨ Pamer ava di <#{BOT_SETTINGS.get('ch_pamer_ava')}>\n\n"
        f"────────────────────────\n\n"
        f"Jangan lupa baca <#{BOT_SETTINGS.get('ch_rules')}>!\n"
        f"Selamat belanja, enjoy! ❤️\n\n"
        f"────────────────────────"
    )
    footer = BOT_SETTINGS.get("welcome_footer", "MZKIX").replace("{count}", str(member.guild.member_count)).replace("{name}", member.name)
    e.set_footer(text=footer)
    try:
        welcome_file = await buat_welcome_card(member)
        e.set_image(url="attachment://welcome_mzkix.png")
        await ch.send(content=f"{member.mention} Selamat datang! 🎉", embed=e, file=welcome_file)
    except Exception as err:
        print(f"Gagal bikin welcome card: {err}")
        e.set_image(url=get_banner("banner_welcome"))
        await ch.send(content=f"{member.mention} Selamat datang! 🎉", embed=e)

@bot.event
async def on_member_remove(member):
    if not BOT_SETTINGS.get("goodbye_on", True):
        return
    ch = get_ch("ch_goodbye")
    if not ch:
        return
    e = discord.Embed(title=f"👋 {BOT_SETTINGS.get('goodbye_title','SAMPAI JUMPA!')} 😢", description=(f"**{member.name}** telah meninggalkan **MZKIX**.\n\n{BOT_SETTINGS.get('goodbye_desc','Terima kasih sudah mampir!')}\n\nPintu MZKIX selalu terbuka buat kamu balik lagi! 💎"), color=0xFF4444)
    e.set_footer(text=BOT_SETTINGS.get("bot_footer", "MZKIX"))
    try:
        f = await buat_goodbye_card(member)
        e.set_image(url="attachment://goodbye_mzkix.png")
        await ch.send(embed=e, file=f)
    except Exception as err:
        print(f"Gagal goodbye: {err}")
        e.set_image(url=get_banner("banner_main"))
        await ch.send(embed=e)

# ============================================================================
# BAGIAN 4 - VERIFIKASI & ROLE
# ============================================================================
class VerifView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="✅ Verifikasi Sekarang", style=discord.ButtonStyle.success, custom_id="verif_btn", emoji="✅")
    async def verif(self, interaction: discord.Interaction, button: discord.ui.Button):
        if BOT_SETTINGS.get("maintenance", False):
            await interaction.response.send_message(BOT_SETTINGS.get("maintenance_msg", "Maintenance!"), ephemeral=True)
            return
        role_name = BOT_SETTINGS.get("verif_role_name", "Member")
        role = discord.utils.get(interaction.guild.roles, name=role_name)
        if not role:
            role = await interaction.guild.create_role(name=role_name, colour=discord.Colour.green())
        if role in interaction.user.roles:
            await interaction.response.send_message("Lu udah terverifikasi!", ephemeral=True)
            return
        await interaction.user.add_roles(role)
        await interaction.response.send_message(f"✅ Berhasil verifikasi! Selamat datang di MZKIX, {interaction.user.mention}!\n\n🛒 Lihat pricelist di <#{BOT_SETTINGS.get('ch_pricelist')}>\n🎫 Order di <#{BOT_SETTINGS.get('ch_ticket')}>", ephemeral=True)

class RoleView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="💎 Buyer Robux", style=discord.ButtonStyle.primary, custom_id="r_buyer_robux")
    async def b1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await toggle_role(interaction, "Buyer Robux")
    @discord.ui.button(label="👾 Buyer Akun", style=discord.ButtonStyle.primary, custom_id="r_buyer_akun")
    async def b2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await toggle_role(interaction, "Buyer Akun")
    @discord.ui.button(label="🛠️ Buyer Jasa", style=discord.ButtonStyle.primary, custom_id="r_buyer_jasa")
    async def b3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await toggle_role(interaction, "Buyer Jasa")
    @discord.ui.button(label="💎 Seller", style=discord.ButtonStyle.success, custom_id="r_seller")
    async def b4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await toggle_role(interaction, "Seller")
    @discord.ui.button(label="📢 Notif Promo", style=discord.ButtonStyle.secondary, custom_id="r_notif")
    async def b5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await toggle_role(interaction, "Notif Promo")
    @discord.ui.button(label="🎁 Giveaway", style=discord.ButtonStyle.secondary, custom_id="r_giveaway")
    async def b6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await toggle_role(interaction, "Giveaway")

async def toggle_role(interaction, name):
    role = discord.utils.get(interaction.guild.roles, name=name)
    if not role:
        role = await interaction.guild.create_role(name=name)
    if role in interaction.user.roles:
        await interaction.user.remove_roles(role)
        await interaction.response.send_message(f"❌ Role `{name}` dihapus!", ephemeral=True)
    else:
        await interaction.user.add_roles(role)
        await interaction.response.send_message(f"✅ Role `{name}` ditambahkan!", ephemeral=True)

# ============================================================================
# BAGIAN 5 - PRICELIST (Harga dari Settings, bisa diganti dari DC)
# ============================================================================
def build_pricelist_embeds(interaction):
    s = BOT_SETTINGS
    avatar = bot.user.display_avatar.url if bot.user else None
    e1 = discord.Embed(title="🛒 PRICELIST MZKIX • SUPER LENGKAP 🌟", description="**12 Jualan Terbaik • Harga Termurah • Kualitas Sultan!**\n\nScroll ke bawah untuk lihat semua harga! 👇\n\n────────────────────────", color=get_color("bot_color_pricelist"))
    e1.set_author(name=s.get("bot_name", "MZKIX"), icon_url=avatar)
    e1.set_image(url=s.get("banner_pricelist", BANNER_PRICELIST))
    e1.set_footer(text=s.get("bot_footer", "MZKIX"))
    e2 = discord.Embed(title="💎 ROBUX & ROBLOX", description=(
        f"**💎 1. Robux Visend**\n`100 R$ - Rp {fmt_rp(s.get('harga_visend_100',15000))}` | `500 R$ - Rp {fmt_rp(s.get('harga_visend_500',70000))}` | `1000 R$ - Rp {fmt_rp(s.get('harga_visend_1000',135000))}`\n⚡ *Proses Cepat • Via Gift / Gamepass*\n\n"
        f"**💎 2. Robux Vilog**\n`100 R$ - Rp {fmt_rp(s.get('harga_vilog_100',13000))}` | `500 R$ - Rp {fmt_rp(s.get('harga_vilog_500',60000))}` | `1000 R$ - Rp {fmt_rp(s.get('harga_vilog_1000',115000))}`\n⚡ *Harga Murah • Via Login - Aman 100%*\n\n"
        f"**👑 3. Roblox Plus**\n`1 Bulan - Rp {fmt_rp(s.get('harga_roblox_plus_1',25000))}` | `3 Bulan - Rp {fmt_rp(s.get('harga_roblox_plus_3',65000))}`\n✨ *Premium Features Roblox*\n\n"
        f"**🎩 4. Item Limited / 8 Bit**\n`Harga Sesuai Pasaran - Chat Admin`\n🔥 *Limited Stock • Rare Item*\n\n"
        f"**👾 5. Jual Beli Akun Roblox**\n`Akun Polosan - Mulai Rp {fmt_rp(s.get('harga_akun_polos',10000))}`\n`Akun Sultan / Full Item - Chat Admin`\n🛡️ *100% Aman • Ganti Data Full*\n\n"
        f"**📦 6. Rekber / Rekbar Aman**\n`Fee Rekber - {s.get('harga_rekber_fee',5)}% / Min Rp {fmt_rp(s.get('harga_rekber_min',5000))}`\n🛡️ *Admin Jadi Perantara • Anti Scam*"), color=0x00FF88)
    e2.set_image(url=s.get("banner_robux", BANNER_MAIN))
    e3 = discord.Embed(title="🛠️ JASA MZKIX • PROFESIONAL", description=(
        f"**🤖 7. Jasa Buat Bot DC**\n`Bot Simple - Mulai Rp {fmt_rp(s.get('harga_bot_simple',30000))}` | `Bot Full Fitur - Mulai Rp {fmt_rp(s.get('harga_bot_full',100000))}`\n⚡ *Custom Sesuai Request Kamu*\n\n"
        f"**🖥️ 8. Jasa Setup Server DC**\n`Setup Basic - Rp {fmt_rp(s.get('harga_setup_basic',25000))}` | `Setup Full - Rp {fmt_rp(s.get('harga_setup_full',75000))}`\n✨ *Kayak Server MZKIX Ini!*\n\n"
        f"**🛠️ 9. Jasa Perbaiki Server DC**\n`Perbaiki Channel / Role / Bot Error - Mulai Rp {fmt_rp(s.get('harga_perbaiki_server',20000))}`\n🔧 *Server Berantakan? Kita Rapihin!*\n\n"
        f"**💻 10. Jasa Perbaiki Codingan**\n`Fix Error Kecil - Mulai Rp {fmt_rp(s.get('harga_perbaiki_coding',15000))}` | `Fix Project Besar - Chat Admin`\n🐛 *Python / JS / HTML / Bot DC*\n\n"
        f"**🎨 11. Jasa Desain / Logo / Banner**\n`Logo Simple - Rp {fmt_rp(s.get('harga_logo',15000))}` | `Banner Server - Rp {fmt_rp(s.get('harga_banner',25000))}` | `Paket Full Branding - Rp {fmt_rp(s.get('harga_branding',50000))}`\n🎨 *Desain Keren • Revisi Sampai Puas*\n\n"
        f"**🖥️ 12. Jasa Hosting Bot 24 Jam**\n`1 Bulan - Rp {fmt_rp(s.get('harga_hosting_1',30000))}` | `3 Bulan - Rp {fmt_rp(s.get('harga_hosting_3',80000))}`\n☁️ *Bot Online 24 Jam • No Down*"), color=0x00AAFF)
    e3.set_image(url=s.get("banner_jasa", BANNER_MAIN))
    e4 = discord.Embed(title="💳 PEMBAYARAN & CARA ORDER", description=(
        "**Scan QRIS Di Bawah Untuk Bayar!** 👇\n\n"
        "**Atas Nama:** MZKIX\n"
        "**Metode:** QRIS / DANA / OVO / GOPAY / BANK\n\n"
        "────────────────────────\n\n"
        "**🎫 CARA ORDER:**\n"
        f"1️⃣ Buka Ticket di <#{s.get('ch_ticket')}>\n"
        "2️⃣ Isi: Produk + Nominal + Metode Bayar\n"
        "3️⃣ Bayar via QRIS di bawah\n"
        "4️⃣ Kirim Bukti -> Admin Proses!\n\n"
        "⚡ **Fast Respon** | 🛡️ **Aman 100%** | 💎 **Garansi Full**\n"
        f"⭐ Lihat Testi di <#{s.get('ch_reputation')}> & Vouch di <#{s.get('ch_vouch')}>"), color=0xFF4444)
    e4.set_image(url=s.get("qris", QRIS_MZKIX))
    e4.set_footer(text="MZKIX • Jangan Transfer Sebelum Admin Konfirmasi!")
    return [e1, e2, e3, e4]

@bot.tree.command(name="setup-pricelist", description="Kirim Pricelist (Harga dari Settings)")
async def setup_pricelist(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    ch = get_ch("ch_pricelist")
    embeds = build_pricelist_embeds(interaction)
    for e in embeds:
        await ch.send(embed=e)
    await interaction.response.send_message(f"✅ Pricelist dikirim ke {ch.mention}!", ephemeral=True)

# ============================================================================
# BAGIAN 6 - TICKET
# ============================================================================
class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="🎫 Buka Ticket", style=discord.ButtonStyle.primary, custom_id="open_ticket", emoji="🎫")
    async def open_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        if BOT_SETTINGS.get("maintenance", False):
            await interaction.response.send_message(BOT_SETTINGS.get("maintenance_msg", "Maintenance!"), ephemeral=True)
            return
        if not BOT_SETTINGS.get("ticket_on", True):
            await interaction.response.send_message("❌ Ticket lagi dimatiin sama admin!", ephemeral=True)
            return
        guild = interaction.guild
        overwrites = {guild.default_role: discord.PermissionOverwrite(view_channel=False), interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True), guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True)}
        for role in guild.roles:
            if role.permissions.administrator:
                overwrites[role] = discord.PermissionOverwrite(view_channel=True, send_messages=True)
        category = discord.utils.get(guild.categories, name="TICKET")
        if not category:
            category = await guild.create_category("TICKET")
        channel = await guild.create_text_channel(f"ticket-{interaction.user.name}", category=category, overwrites=overwrites)
        avatar = bot.user.display_avatar.url if bot.user else None
        e = discord.Embed(title="🎫 TICKET MZKIX • SELAMAT DATANG!", description=(f"Halo {interaction.user.mention}!\n\n{BOT_SETTINGS.get('ticket_welcome','Terima kasih sudah buka ticket!')}\n\n────────────────────────\n\n**📝 FORMAT ORDER:**\n{BOT_SETTINGS.get('ticket_format','Produk: | Nominal: | Metode Bayar:')}\n\n────────────────────────\n\n**💳 BAYAR VIA QRIS DI BAWAH:**\nScan QR di bawah, kirim bukti di sini!\n\nAdmin akan segera merespon! ⚡"), color=get_color("bot_color_ticket"))
        e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
        e.set_image(url=BOT_SETTINGS.get("qris", QRIS_MZKIX))
        e.set_footer(text="MZKIX • Jangan Share Password Ke Siapapun!")
        await channel.send(content="@here", embed=e, view=CloseTicketView())
        log_ch = get_ch("ch_logs")
        if log_ch:
            log_e = mzkix_embed("📋 TICKET DIBUKA", f"👤 **User:** {interaction.user.mention} ({interaction.user.name})\n📅 **Tanggal:** {datetime.now().strftime('%d/%m/%Y %H:%M')}\n📂 **Channel:** {channel.mention}", color=0x00FF88)
            await log_ch.send(embed=log_e)
        await interaction.response.send_message(f"✅ Ticket dibuat! {channel.mention}", ephemeral=True)

class CloseTicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="🔒 Close Ticket", style=discord.ButtonStyle.danger, custom_id="close_ticket")
    async def close(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f"Ticket akan ditutup dalam {BOT_SETTINGS.get('auto_delete_ticket',5)} detik...", ephemeral=True)
        log_ch = get_ch("ch_logs")
        if log_ch:
            log_e = mzkix_embed("📋 TICKET DITUTUP", f"📂 **Channel:** {interaction.channel.name}\n👤 **Ditutup oleh:** {interaction.user.mention}\n📅 **Tanggal:** {datetime.now().strftime('%d/%m/%Y %H:%M')}", color=0xFF4444)
            await log_ch.send(embed=log_e)
        await discord.utils.sleep_until(datetime.now() + timedelta(seconds=BOT_SETTINGS.get("auto_delete_ticket", 5)))
        try:
            await interaction.channel.delete()
        except:
            pass

@bot.tree.command(name="setup-ticket", description="Kirim Ticket")
async def setup_ticket(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    ch = get_ch("ch_ticket")
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title=f"🎫 {BOT_SETTINGS.get('ticket_title','OPEN TICKET • MZKIX')} 🌟", description=(f"**{BOT_SETTINGS.get('ticket_desc','Mau Order? Gampang Banget!')}**\n\n💎 Robux Visend / Vilog | 👑 Roblox Plus | 🎩 Item Limited\n👾 Jual Beli Akun | 📦 Rekber Aman\n🤖 Bot DC | 🖥️ Setup Server | 🛠️ Perbaiki Server\n💻 Perbaiki Codingan | 🎨 Desain | 🖥️ Hosting Bot\n\n────────────────────────\n\n**CARA ORDER:**\n1️⃣ Klik **🎫 Buka Ticket** di bawah\n2️⃣ Isi Format Orderan\n3️⃣ Bayar via QRIS (Lihat di bawah)\n4️⃣ Admin Proses < 5 Menit!\n\n────────────────────────\n\n⚡ Fast Respon | 🛡️ Aman 100% | 💎 Garansi Full\n⭐ Udah 100+ Testi & Vouch!"), color=get_color("bot_color_ticket"))
    e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    e.set_image(url=get_banner("banner_ticket"))
    e.set_footer(text="MZKIX • Jangan DM Admin Langsung, Buka Ticket!")
    e_qr = discord.Embed(title="📱 SCAN QRIS MZKIX", description="**Scan untuk bayar semua produk MZKIX!**\n\nAtas Nama: MZKIX\nMetode: QRIS / DANA / OVO / GOPAY\n\nSetelah bayar, kirim bukti di ticket ya!", color=0xFFD700)
    e_qr.set_image(url=BOT_SETTINGS.get("qris", QRIS_MZKIX))
    await ch.send(embed=e, view=TicketView())
    await ch.send(embed=e_qr)
    await interaction.response.send_message(f"✅ Ticket dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="setup-verifikasi", description="Kirim panel verifikasi")
async def setup_verif(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    ch = get_ch("ch_verifikasi")
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title=f"✅ {BOT_SETTINGS.get('verif_title','VERIFIKASI MZKIX')} 🌟", description=(f"**Selamat Datang di MZKIX!**\n\n{BOT_SETTINGS.get('verif_desc','Verifikasi dulu!')}\n\n────────────────────────\n\n**Kenapa Harus Verifikasi?**\n🛡️ Biar server aman dari bot & scammer\n✨ Buka akses ke semua channel\n🎁 Bisa ikut giveaway & promo\n\n────────────────────────\n\n**Cara Verifikasi:**\nKlik tombol **✅ Verifikasi Sekarang** di bawah!"), color=0x00FF88)
    e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    e.set_image(url=get_banner("banner_main"))
    e.set_footer(text=BOT_SETTINGS.get("bot_footer", "MZKIX"))
    await ch.send(embed=e, view=VerifView())
    await interaction.response.send_message(f"✅ Verifikasi dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="setup-role", description="Kirim panel ambil role")
async def setup_role(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    ch = get_ch("ch_role")
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title=f"🎭 {BOT_SETTINGS.get('role_title','AMBIL ROLE MZKIX')} ✨", description=(f"**{BOT_SETTINGS.get('role_desc','Pilih Role Kamu!')}**\n\n💎 **Buyer Robux** - Kamu suka beli Robux\n👾 **Buyer Akun** - Kamu cari akun Roblox\n🛠️ **Buyer Jasa** - Kamu butuh jasa bot / server / desain\n💎 **Seller** - Kamu mau jualan di MZKIX\n📢 **Notif Promo** - Biar ga ketinggalan promo!\n🎁 **Giveaway** - Biar dapet notif giveaway!\n\n────────────────────────\n\nKlik tombol di bawah! Klik lagi untuk hapus role!"), color=0x9B59B6)
    e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    e.set_image(url=get_banner("banner_main"))
    await ch.send(embed=e, view=RoleView())
    await interaction.response.send_message(f"✅ Role dikirim ke {ch.mention}!", ephemeral=True)

# ============================================================================
# BAGIAN 7 - SULTAN, TESTI, VOUCH
# ============================================================================
@bot.tree.command(name="top-sultan", description="Lihat Top Sultan")
async def top_sultan(interaction: discord.Interaction):
    if not BOT_SETTINGS.get("sultan_on", True):
        await interaction.response.send_message("Sultan lagi dimatiin!", ephemeral=True)
        return
    if not sultan_data:
        await interaction.response.send_message("Belum ada sultan!", ephemeral=True)
        return
    sorted_sultan = sorted(sultan_data.items(), key=lambda x: x[1], reverse=True)[:10]
    desc = f"👑 **{BOT_SETTINGS.get('sultan_title','TOP SULTAN MZKIX')}**\n────────────────────────\n\n"
    medals = ["🥇", "🥈", "🥉"]
    for i, (uid, total) in enumerate(sorted_sultan):
        member = interaction.guild.get_member(uid)
        name = member.mention if member else f"<@{uid}>"
        medal = medals[i] if i < 3 else f"#{i+1}"
        desc += f"{medal} {name} - **Rp {fmt_rp(total)}**\n"
    desc += "\n────────────────────────\n\n👑 *Terima kasih Sultan! Kalian yang buat MZKIX hidup!*"
    e = mzkix_embed(f"👑 {BOT_SETTINGS.get('sultan_title','TOP SULTAN MZKIX')}", desc, color=0xFFD700)
    e.set_image(url=get_banner("banner_main"))
    ch = get_ch("ch_sultan")
    await ch.send(embed=e)
    await interaction.response.send_message(f"✅ Top Sultan dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="testi", description="Buat Testi (Admin)")
async def testi(interaction: discord.Interaction, pembeli: discord.Member, produk: str, nominal: int, bukti1: discord.Attachment = None, bukti2: discord.Attachment = None):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Lu bukan admin!", ephemeral=True)
        return
    global testi_counter
    testi_counter += 1
    tanggal = datetime.now().strftime("%m/%d/%y")
    nominal_str = fmt_rp(nominal)
    sultan_data[pembeli.id] = sultan_data.get(pembeli.id, 0) + nominal
    save_data()
    avatar = bot.user.display_avatar.url if bot.user else None
    embed = discord.Embed(color=get_color("bot_color"))
    embed.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    embed.description = (f"⭐ **{BOT_SETTINGS.get('testi_title','PESANAN SELESAI')}**\n────────────────────────\n\n🎫 **No Testi:** `#{testi_counter}`\n👤 **Pembeli:** {pembeli.mention} ( {pembeli.name} )\n➕ **Produk:** `{produk}`\n🪙 **Nominal:** `{nominal_str}`\n📅 **Tanggal:** `{tanggal}`\n✅ **Status:** `Done`\n\n────────────────────────\n\n⭐ *Terima kasih sudah membeli dan mempercayai toko kami!*\n\n────────────────────────")
    embed.set_footer(text=BOT_SETTINGS.get("bot_footer", "MZKIX"))
    if bukti1:
        embed.set_image(url=bukti1.url)
    target = get_ch("ch_reputation")
    await target.send(embed=embed)
    if bukti2:
        await target.send(bukti2.url)
    await interaction.response.send_message(f"✅ Testi #{testi_counter} buat {pembeli.mention} udah dikirim ke {target.mention}!", ephemeral=True)

@bot.tree.command(name="vouch", description="Buat Vouch (Admin)")
async def vouch(interaction: discord.Interaction, pelanggan: discord.Member, produk: str, rating: int, ulasan: str = "-", seller: discord.Member = None, id_tiket: str = ""):
    if rating < 1 or rating > 5:
        await interaction.response.send_message("Rating harus 1-5!", ephemeral=True)
        return
    global vouch_counter
    vouch_counter += 1
    save_data()
    stars = "⭐" * rating
    seller_name = seller.display_name if seller else interaction.user.display_name
    tiket_str = id_tiket if id_tiket else f"#MZKIX-{random.randint(100, 999)}"
    avatar = bot.user.display_avatar.url if bot.user else None
    embed = discord.Embed(color=get_color("bot_color_vouch"))
    embed.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    embed.description = (f"🧾 **Vouch #{vouch_counter}**\n────────────────────────\n\n👤 **Pelanggan:** {pelanggan.mention} ( {pelanggan.name} )\n➕ **Layanan Produk:** `{produk}`\n⭐ **Ratting:** {stars} ( {rating} / 5 )\n✨ **Ulasan:** {ulasan}\n🛡️ **Seller / Staff:** `{seller_name}`\n🎫 **ID Tiket:** `{tiket_str}`\n\n────────────────────────")
    embed.set_image(url=get_banner("banner_main"))
    embed.set_footer(text=BOT_SETTINGS.get("bot_footer", "MZKIX"))
    target = get_ch("ch_vouch")
    msg = await target.send(embed=embed)
    if BOT_SETTINGS.get("vouch_react", True):
        await msg.add_reaction("⭐")
        await msg.add_reaction("❤️")
    await interaction.response.send_message(f"✅ Vouch #{vouch_counter} buat {pelanggan.mention} udah dikirim ke {target.mention}!", ephemeral=True)

@bot.tree.command(name="vouch-buyer", description="Kasih Vouch buat Seller (Buyer)")
async def vouch_buyer(interaction: discord.Interaction):
    class VouchModal(discord.ui.Modal, title="Kasih Vouch MZKIX"):
        produk = discord.ui.TextInput(label="Produk yang dibeli", placeholder="Robux Visend 500 R$", required=True)
        rating = discord.ui.TextInput(label="Rating 1-5", placeholder="5", required=True, max_length=1)
        ulasan = discord.ui.TextInput(label="Ulasan", placeholder="Fast respon, aman banget!", required=False, style=discord.TextStyle.paragraph)
        seller = discord.ui.TextInput(label="Nama Seller / Staff", placeholder="noname", required=True)
        id_tiket = discord.ui.TextInput(label="ID Tiket", placeholder="MZKIX-123", required=True)
        async def on_submit(self, inter: discord.Interaction):
            global vouch_counter
            vouch_counter += 1
            save_data()
            try:
                r = int(self.rating.value)
                if r < 1 or r > 5:
                    r = 5
            except:
                r = 5
            stars = "⭐" * r
            avatar = bot.user.display_avatar.url if bot.user else None
            embed = discord.Embed(color=get_color("bot_color_vouch"))
            embed.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
            embed.description = (f"🧾 **Vouch #{vouch_counter}**\n────────────────────────\n\n👤 **Pelanggan:** {inter.user.mention} ( {inter.user.name} )\n➕ **Layanan Produk:** `{self.produk.value}`\n⭐ **Ratting:** {stars} ( {r} / 5 )\n✨ **Ulasan:** {self.ulasan.value or '-'}\n🛡️ **Seller / Staff:** `{self.seller.value}`\n🎫 **ID Tiket:** `#{self.id_tiket.value}`\n\n────────────────────────")
            embed.set_image(url=get_banner("banner_main"))
            embed.set_footer(text=BOT_SETTINGS.get("bot_footer", "MZKIX"))
            target = get_ch("ch_vouch")
            await target.send(embed=embed)
            await inter.response.send_message(f"✅ Makasih vouch nya! Vouch #{vouch_counter} udah dikirim!", ephemeral=True)
    await interaction.response.send_modal(VouchModal())

# ============================================================================
# BAGIAN 8 - PAMER AVA
# ============================================================================
class PamerAvaModal(discord.ui.Modal, title="Pamer Ava MZKIX"):
    judul = discord.ui.TextInput(label="Judul / Nama Ava Lu", placeholder="Ava Anime Keren Gue", required=True, max_length=50)
    deskripsi = discord.ui.TextInput(label="Deskripsi / Caption", placeholder="Rate 1-10 dong puh...", required=False, style=discord.TextStyle.paragraph, max_length=200)
    link = discord.ui.TextInput(label="Link Foto Ava (Opsional)", placeholder="https://i.imgur.com/xxx.png", required=False)
    async def on_submit(self, inter: discord.Interaction):
        avatar = bot.user.display_avatar.url if bot.user else None
        e = discord.Embed(color=0xFF00FF)
        e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
        e.description = (f"✨ **PAMER AVA BARU!**\n\n👤 **Dari:** {inter.user.mention} ({inter.user.name})\n🎨 **Judul:** `{self.judul.value}`\n💬 **Caption:** {self.deskripsi.value or '-'}\n\n────────────────────────\n\n❤️ React ❤️ kalo suka!\n💬 Komen rate 1-10 di bawah!")
        e.set_footer(text="MZKIX • Pamer Ava • Aman • Cepat • Terpercaya")
        if self.link.value:
            e.set_image(url=self.link.value)
            target = get_ch("ch_pamer_ava")
            msg = await target.send(embed=e)
            if BOT_SETTINGS.get("pamer_ava_react", True):
                await msg.add_reaction("❤️")
                await msg.add_reaction("🔥")
                await msg.add_reaction("⭐")
            await inter.response.send_message(f"✅ Ava lu udah dipamerin di {target.mention}!", ephemeral=True)
        else:
            await inter.response.send_message("📸 Oke! Sekarang kirim foto ava lu pake command `/pamer-ava-upload` + attach foto lu!", ephemeral=True)

class PamerAvaView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="✨ Pamerin Ava Gue", style=discord.ButtonStyle.primary, custom_id="pamer_ava_btn", emoji="✨")
    async def pamer(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not BOT_SETTINGS.get("pamer_ava_on", True):
            await interaction.response.send_message("Pamer Ava lagi dimatiin!", ephemeral=True)
            return
        await interaction.response.send_modal(PamerAvaModal())

@bot.tree.command(name="setup-pamer-ava", description="Kirim Panel Pamer Ava (Admin)")
async def setup_pamer_ava(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    ch = get_ch("ch_pamer_ava")
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title=f"✨ {BOT_SETTINGS.get('pamer_title','PAMER AVA • MZKIX')} 🎨", description=(f"**{BOT_SETTINGS.get('pamer_desc','Pamerin Avatar Terkeren Lu!')}**\n\n────────────────────────\n\nPunya ava anime keren? Ava Roblox lucu? Atau foto profil aesthetic?\nPamerin disini biar semua orang liat!\n\n────────────────────────\n\n**CARA PAMER:**\n1️⃣ Klik **✨ Pamerin Ava Gue** di bawah\n2️⃣ Isi Judul + Caption + Link Foto lu\n3️⃣ Ava lu langsung ke-post di channel ini!\n\n────────────────────────\n\n**RULES:**\n{BOT_SETTINGS.get('pamer_rules','No vulgar / No spam')}\n\n────────────────────────\n\nYang paling banyak ❤️ bakal jadi **Ava Of The Week!** 👑"), color=0xFF00FF)
    e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    e.set_image(url=get_banner("banner_main"))
    e.set_footer(text="MZKIX • Pamer Ava • Aman • Cepat • Terpercaya")
    await ch.send(embed=e, view=PamerAvaView())
    await interaction.response.send_message(f"✅ Panel Pamer Ava dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="pamer-ava-upload", description="Upload foto ava lu buat dipamerin")
async def pamer_ava_upload(interaction: discord.Interaction, foto: discord.Attachment, judul: str, caption: str = "-"):
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(color=0xFF00FF)
    e.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=avatar)
    e.description = (f"✨ **PAMER AVA BARU!**\n\n👤 **Dari:** {interaction.user.mention} ({interaction.user.name})\n🎨 **Judul:** `{judul}`\n💬 **Caption:** {caption}\n\n────────────────────────\n\n❤️ React ❤️ kalo suka!\n💬 Komen rate 1-10 di bawah!")
    e.set_image(url=foto.url)
    e.set_footer(text="MZKIX • Pamer Ava • Aman • Cepat • Terpercaya")
    target = get_ch("ch_pamer_ava")
    msg = await target.send(embed=e)
    if BOT_SETTINGS.get("pamer_ava_react", True):
        await msg.add_reaction("❤️")
        await msg.add_reaction("🔥")
        await msg.add_reaction("⭐")
    await interaction.response.send_message(f"✅ Ava lu udah dipamerin di {target.mention}!", ephemeral=True)

# ============================================================================
# BAGIAN 9 - PANEL SETTING BOT SUPER LENGKAP (Semua dari Discord)
# ============================================================================
def settings_main_embed(interaction):
    s = BOT_SETTINGS
    e = discord.Embed(title="⚙️ SETTING BOT MZKIX • SUPER LENGKAP", description=(
        "**Kontrol Penuh Bot Dari Discord! Ga Perlu Buka GitHub Lagi!**\n\n"
        "────────────────────────\n\n"
        "**📊 STATUS FITUR:**\n\n"
        f"👋 Welcome: {on_off(s.get('welcome_on', True))} | 👋 Goodbye: {on_off(s.get('goodbye_on', True))}\n"
        f"🎫 Ticket: {on_off(s.get('ticket_on', True))} | ✅ Verifikasi: {on_off(s.get('verif_on', True))}\n"
        f"🎭 Role: {on_off(s.get('role_on', True))} | 🛒 Pricelist: {on_off(s.get('pricelist_on', True))}\n"
        f"🧾 Vouch: {on_off(s.get('vouch_on', True))} | ⭐ Testi: {on_off(s.get('testi_on', True))}\n"
        f"👑 Sultan: {on_off(s.get('sultan_on', True))} | ✨ Pamer Ava: {on_off(s.get('pamer_ava_on', True))}\n"
        f"🔧 Maintenance: {on_off(s.get('maintenance', False))}\n\n"
        "────────────────────────\n\n"
        f"🤖 **Nama Bot:** `{s.get('bot_name','MZKIX')}`\n"
        f"🎮 **Status:** `{s.get('bot_status','MZKIX')}`\n"
        f"🎨 **Warna:** `{s.get('bot_color','0x2B1A4D')}` | **Prefix:** `{s.get('bot_prefix','!')}`\n"
        f"🖼️ **Banner:** `{str(s.get('banner_main',''))[:50]}...`\n"
        f"💳 **QRIS:** `{str(s.get('qris',''))[:50]}...`\n\n"
        "────────────────────────\n\n"
        "**PILIH MENU DI BAWAH:**\n"
        "🟢 Fitur ON/OFF | 📝 Edit Teks | 💰 Edit Harga | 🖼️ Edit Gambar\n"
        "📂 Edit Channel | 🤖 Edit Bot | 🔧 Maintenance | 🔄 Refresh\n\n"
        "Klik tombol di bawah untuk buka menu setting!"
    ), color=0x00FF88)
    e.set_author(name=s.get("bot_name", "MZKIX"), icon_url=interaction.guild.me.display_avatar.url if interaction.guild.me else None)
    e.set_image(url=s.get("banner_main", BANNER_MAIN))
    e.set_footer(text="MZKIX • Setting Super Lengkap • Admin Only")
    return e

# --- Modal Generik untuk Edit Teks ---
class GenericTextModal(discord.ui.Modal):
    def __init__(self, key, label, title):
        self.key = key
        super().__init__(title=title)
        self.input = discord.ui.TextInput(label=label, default=str(BOT_SETTINGS.get(key, "")), required=True, style=discord.TextStyle.paragraph, max_length=1000)
        self.add_item(self.input)
    async def on_submit(self, inter: discord.Interaction):
        BOT_SETTINGS[self.key] = self.input.value
        save_settings()
        await inter.response.send_message(f"✅ `{self.key}` diganti jadi:\n`{self.input.value[:200]}`", ephemeral=True)

class GenericSingleModal(discord.ui.Modal):
    def __init__(self, key, label, title):
        self.key = key
        super().__init__(title=title)
        self.input = discord.ui.TextInput(label=label, default=str(BOT_SETTINGS.get(key, "")), required=True, max_length=200)
        self.add_item(self.input)
    async def on_submit(self, inter: discord.Interaction):
        BOT_SETTINGS[self.key] = self.input.value
        save_settings()
        if self.key == "bot_status":
            await inter.client.change_presence(activity=discord.Game(name=self.input.value))
        await inter.response.send_message(f"✅ `{self.key}` diganti jadi: `{self.input.value}`", ephemeral=True)

class GenericHargaModal(discord.ui.Modal):
    def __init__(self, key, label, title):
        self.key = key
        super().__init__(title=title)
        self.input = discord.ui.TextInput(label=label, default=str(BOT_SETTINGS.get(key, 0)), required=True, max_length=20)
        self.add_item(self.input)
    async def on_submit(self, inter: discord.Interaction):
        try:
            BOT_SETTINGS[self.key] = int(self.input.value.replace(".", "").replace(",", "").replace("Rp", "").strip())
            save_settings()
            await inter.response.send_message(f"✅ Harga `{self.key}` diganti jadi Rp {fmt_rp(BOT_SETTINGS[self.key])}!\n\nJangan lupa ketik `/setup-pricelist` lagi biar ke-update!", ephemeral=True)
        except:
            await inter.response.send_message("❌ Harus angka! Contoh: 15000", ephemeral=True)

class GenericChannelModal(discord.ui.Modal):
    def __init__(self, key, label, title):
        self.key = key
        super().__init__(title=title)
        self.input = discord.ui.TextInput(label=label, default=str(BOT_SETTINGS.get(key, "")), required=True, max_length=30)
        self.add_item(self.input)
    async def on_submit(self, inter: discord.Interaction):
        try:
            BOT_SETTINGS[self.key] = int(self.input.value.strip())
            save_settings()
            await inter.response.send_message(f"✅ Channel `{self.key}` diganti ke <#{BOT_SETTINGS[self.key]}>!", ephemeral=True)
        except:
            await inter.response.send_message("❌ ID harus angka!", ephemeral=True)

# --- View: Fitur ON/OFF ---
class FiturView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    async def toggle(self, interaction, key):
        BOT_SETTINGS[key] = not BOT_SETTINGS.get(key, True)
        save_settings()
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())
    @discord.ui.button(label="Welcome ON/OFF", style=discord.ButtonStyle.primary, emoji="👋")
    async def a1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "welcome_on")
    @discord.ui.button(label="Goodbye ON/OFF", style=discord.ButtonStyle.primary, emoji="👋")
    async def a2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "goodbye_on")
    @discord.ui.button(label="Ticket ON/OFF", style=discord.ButtonStyle.primary, emoji="🎫")
    async def a3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "ticket_on")
    @discord.ui.button(label="Verifikasi ON/OFF", style=discord.ButtonStyle.primary, emoji="✅")
    async def a4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "verif_on")
    @discord.ui.button(label="Role ON/OFF", style=discord.ButtonStyle.primary, emoji="🎭")
    async def a5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "role_on")
    @discord.ui.button(label="Pricelist ON/OFF", style=discord.ButtonStyle.primary, emoji="🛒")
    async def a6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "pricelist_on")
    @discord.ui.button(label="Vouch ON/OFF", style=discord.ButtonStyle.secondary, emoji="🧾")
    async def a7(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "vouch_on")
    @discord.ui.button(label="Testi ON/OFF", style=discord.ButtonStyle.secondary, emoji="⭐")
    async def a8(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "testi_on")
    @discord.ui.button(label="Sultan ON/OFF", style=discord.ButtonStyle.secondary, emoji="👑")
    async def a9(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "sultan_on")
    @discord.ui.button(label="Pamer Ava ON/OFF", style=discord.ButtonStyle.secondary, emoji="✨")
    async def a10(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "pamer_ava_on")
    @discord.ui.button(label="Auto React Vouch", style=discord.ButtonStyle.success, emoji="⭐")
    async def a11(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "vouch_react")
    @discord.ui.button(label="Auto React Pamer Ava", style=discord.ButtonStyle.success, emoji="✨")
    async def a12(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.toggle(interaction, "pamer_ava_react")
    @discord.ui.button(label="⬅️ Balik ke Setting Utama", style=discord.ButtonStyle.danger, emoji="⬅️")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())

# --- View: Edit Teks ---
class TeksView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Edit Judul Welcome", style=discord.ButtonStyle.primary, emoji="👋")
    async def t1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("welcome_title", "Judul Welcome Baru", "Edit Judul Welcome"))
    @discord.ui.button(label="Edit Deskripsi Welcome", style=discord.ButtonStyle.primary, emoji="👋")
    async def t2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("welcome_desc", "Deskripsi Welcome Baru", "Edit Deskripsi Welcome"))
    @discord.ui.button(label="Edit Judul Goodbye", style=discord.ButtonStyle.primary, emoji="👋")
    async def t3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("goodbye_title", "Judul Goodbye Baru", "Edit Judul Goodbye"))
    @discord.ui.button(label="Edit Deskripsi Goodbye", style=discord.ButtonStyle.primary, emoji="👋")
    async def t4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("goodbye_desc", "Deskripsi Goodbye Baru", "Edit Deskripsi Goodbye"))
    @discord.ui.button(label="Edit Judul Verifikasi", style=discord.ButtonStyle.secondary, emoji="✅")
    async def t5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("verif_title", "Judul Verifikasi Baru", "Edit Verifikasi"))
    @discord.ui.button(label="Edit Deskripsi Verifikasi", style=discord.ButtonStyle.secondary, emoji="✅")
    async def t6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("verif_desc", "Deskripsi Verifikasi Baru", "Edit Verifikasi"))
    @discord.ui.button(label="Edit Judul Role", style=discord.ButtonStyle.secondary, emoji="🎭")
    async def t7(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("role_title", "Judul Role Baru", "Edit Role"))
    @discord.ui.button(label="Edit Judul Ticket", style=discord.ButtonStyle.success, emoji="🎫")
    async def t8(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("ticket_title", "Judul Ticket Baru", "Edit Ticket"))
    @discord.ui.button(label="Edit Deskripsi Ticket", style=discord.ButtonStyle.success, emoji="🎫")
    async def t9(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("ticket_desc", "Deskripsi Ticket Baru", "Edit Ticket"))
    @discord.ui.button(label="Edit Format Ticket", style=discord.ButtonStyle.success, emoji="🎫")
    async def t10(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("ticket_format", "Format Ticket Baru", "Edit Format Ticket"))
    @discord.ui.button(label="Edit Judul Pamer Ava", style=discord.ButtonStyle.success, emoji="✨")
    async def t11(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("pamer_title", "Judul Pamer Ava Baru", "Edit Pamer Ava"))
    @discord.ui.button(label="Edit Rules Pamer Ava", style=discord.ButtonStyle.success, emoji="✨")
    async def t12(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericTextModal("pamer_rules", "Rules Pamer Ava Baru", "Edit Rules Pamer Ava"))
    @discord.ui.button(label="Edit Teks Welcome Card", style=discord.ButtonStyle.danger, emoji="🖼️")
    async def t13(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("welcome_card_text", "Teks Welcome Card (WELCOME)", "Edit Welcome Card"))
    @discord.ui.button(label="Edit Teks Goodbye Card", style=discord.ButtonStyle.danger, emoji="🖼️")
    async def t14(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("goodbye_card_text", "Teks Goodbye Card (GOODBYE)", "Edit Goodbye Card"))
    @discord.ui.button(label="⬅️ Balik", style=discord.ButtonStyle.danger, emoji="⬅️")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())

# --- View: Edit Harga ---
class HargaView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Visend 100 R$", style=discord.ButtonStyle.primary, emoji="💎")
    async def h1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_visend_100", "Harga Visend 100 R$ (angka)", "Edit Harga Visend 100"))
    @discord.ui.button(label="Visend 500 R$", style=discord.ButtonStyle.primary, emoji="💎")
    async def h2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_visend_500", "Harga Visend 500 R$", "Edit Harga Visend 500"))
    @discord.ui.button(label="Visend 1000 R$", style=discord.ButtonStyle.primary, emoji="💎")
    async def h3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_visend_1000", "Harga Visend 1000 R$", "Edit Harga Visend 1000"))
    @discord.ui.button(label="Vilog 100 R$", style=discord.ButtonStyle.primary, emoji="💎")
    async def h4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_vilog_100", "Harga Vilog 100 R$", "Edit Harga Vilog 100"))
    @discord.ui.button(label="Vilog 500 R$", style=discord.ButtonStyle.primary, emoji="💎")
    async def h5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_vilog_500", "Harga Vilog 500 R$", "Edit Harga Vilog 500"))
    @discord.ui.button(label="Vilog 1000 R$", style=discord.ButtonStyle.primary, emoji="💎")
    async def h6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_vilog_1000", "Harga Vilog 1000 R$", "Edit Harga Vilog 1000"))
    @discord.ui.button(label="Roblox Plus 1 Bulan", style=discord.ButtonStyle.secondary, emoji="👑")
    async def h7(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_roblox_plus_1", "Harga Roblox Plus 1 Bulan", "Edit Harga Plus 1"))
    @discord.ui.button(label="Roblox Plus 3 Bulan", style=discord.ButtonStyle.secondary, emoji="👑")
    async def h8(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_roblox_plus_3", "Harga Roblox Plus 3 Bulan", "Edit Harga Plus 3"))
    @discord.ui.button(label="Akun Polosan", style=discord.ButtonStyle.secondary, emoji="👾")
    async def h9(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_akun_polos", "Harga Akun Polosan", "Edit Harga Akun"))
    @discord.ui.button(label="Bot Simple", style=discord.ButtonStyle.success, emoji="🤖")
    async def h10(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_bot_simple", "Harga Bot Simple", "Edit Harga Bot Simple"))
    @discord.ui.button(label="Bot Full Fitur", style=discord.ButtonStyle.success, emoji="🤖")
    async def h11(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_bot_full", "Harga Bot Full", "Edit Harga Bot Full"))
    @discord.ui.button(label="Setup Basic", style=discord.ButtonStyle.success, emoji="🖥️")
    async def h12(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_setup_basic", "Harga Setup Basic", "Edit Setup Basic"))
    @discord.ui.button(label="Setup Full", style=discord.ButtonStyle.success, emoji="🖥️")
    async def h13(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_setup_full", "Harga Setup Full", "Edit Setup Full"))
    @discord.ui.button(label="Perbaiki Server", style=discord.ButtonStyle.success, emoji="🛠️")
    async def h14(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_perbaiki_server", "Harga Perbaiki Server", "Edit Perbaiki Server"))
    @discord.ui.button(label="Perbaiki Coding", style=discord.ButtonStyle.success, emoji="💻")
    async def h15(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_perbaiki_coding", "Harga Perbaiki Coding", "Edit Perbaiki Coding"))
    @discord.ui.button(label="Logo", style=discord.ButtonStyle.danger, emoji="🎨")
    async def h16(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_logo", "Harga Logo", "Edit Harga Logo"))
    @discord.ui.button(label="Banner", style=discord.ButtonStyle.danger, emoji="🎨")
    async def h17(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_banner", "Harga Banner", "Edit Harga Banner"))
    @discord.ui.button(label="Branding Full", style=discord.ButtonStyle.danger, emoji="🎨")
    async def h18(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_branding", "Harga Branding", "Edit Harga Branding"))
    @discord.ui.button(label="Hosting 1 Bulan", style=discord.ButtonStyle.danger, emoji="☁️")
    async def h19(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_hosting_1", "Harga Hosting 1 Bulan", "Edit Hosting 1"))
    @discord.ui.button(label="Hosting 3 Bulan", style=discord.ButtonStyle.danger, emoji="☁️")
    async def h20(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("harga_hosting_3", "Harga Hosting 3 Bulan", "Edit Hosting 3"))
    @discord.ui.button(label="⬅️ Balik", style=discord.ButtonStyle.danger, emoji="⬅️")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())

# --- View: Edit Gambar ---
class GambarView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Ganti Banner Utama", style=discord.ButtonStyle.primary, emoji="🖼️")
    async def g1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("banner_main", "Link Banner Utama Baru", "Ganti Banner Utama"))
    @discord.ui.button(label="Ganti Banner Pricelist", style=discord.ButtonStyle.primary, emoji="🖼️")
    async def g2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("banner_pricelist", "Link Banner Pricelist Baru", "Ganti Banner Pricelist"))
    @discord.ui.button(label="Ganti Banner Robux", style=discord.ButtonStyle.primary, emoji="💎")
    async def g3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("banner_robux", "Link Banner Robux Baru", "Ganti Banner Robux"))
    @discord.ui.button(label="Ganti Banner Jasa", style=discord.ButtonStyle.primary, emoji="🛠️")
    async def g4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("banner_jasa", "Link Banner Jasa Baru", "Ganti Banner Jasa"))
    @discord.ui.button(label="Ganti Banner Ticket", style=discord.ButtonStyle.secondary, emoji="🎫")
    async def g5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("banner_ticket", "Link Banner Ticket Baru", "Ganti Banner Ticket"))
    @discord.ui.button(label="Ganti Banner Welcome", style=discord.ButtonStyle.secondary, emoji="👋")
    async def g6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("banner_welcome", "Link Banner Welcome Baru", "Ganti Banner Welcome"))
    @discord.ui.button(label="Ganti QRIS", style=discord.ButtonStyle.success, emoji="💳")
    async def g7(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("qris", "Link QRIS Baru", "Ganti QRIS"))
    @discord.ui.button(label="Ganti File Welcome", style=discord.ButtonStyle.success, emoji="📁")
    async def g8(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("welcome_file", "Nama File Welcome (xxx.jpeg)", "Ganti File Welcome"))
    @discord.ui.button(label="Ganti File Goodbye", style=discord.ButtonStyle.success, emoji="📁")
    async def g9(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("goodbye_file", "Nama File Goodbye (xxx.jpeg)", "Ganti File Goodbye"))
    @discord.ui.button(label="Ganti Warna Welcome Card", style=discord.ButtonStyle.danger, emoji="🎨")
    async def g10(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("welcome_card_color", "Warna RGB (cth: 255,45,45)", "Ganti Warna Card"))
    @discord.ui.button(label="⬅️ Balik", style=discord.ButtonStyle.danger, emoji="⬅️")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())

# --- View: Edit Channel ---
class ChannelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Channel Welcome", style=discord.ButtonStyle.primary, emoji="👋")
    async def c1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_welcome", "ID Channel Welcome Baru", "Ganti Channel Welcome"))
    @discord.ui.button(label="Channel Goodbye", style=discord.ButtonStyle.primary, emoji="👋")
    async def c2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_goodbye", "ID Channel Goodbye Baru", "Ganti Channel Goodbye"))
    @discord.ui.button(label="Channel Verifikasi", style=discord.ButtonStyle.primary, emoji="✅")
    async def c3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_verifikasi", "ID Channel Verifikasi Baru", "Ganti Channel Verifikasi"))
    @discord.ui.button(label="Channel Role", style=discord.ButtonStyle.primary, emoji="🎭")
    async def c4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_role", "ID Channel Role Baru", "Ganti Channel Role"))
    @discord.ui.button(label="Channel Pricelist", style=discord.ButtonStyle.secondary, emoji="🛒")
    async def c5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_pricelist", "ID Channel Pricelist Baru", "Ganti Channel Pricelist"))
    @discord.ui.button(label="Channel Ticket", style=discord.ButtonStyle.secondary, emoji="🎫")
    async def c6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_ticket", "ID Channel Ticket Baru", "Ganti Channel Ticket"))
    @discord.ui.button(label="Channel Logs", style=discord.ButtonStyle.secondary, emoji="📋")
    async def c7(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_logs", "ID Channel Logs Baru", "Ganti Channel Logs"))
    @discord.ui.button(label="Channel Sultan", style=discord.ButtonStyle.success, emoji="👑")
    async def c8(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_sultan", "ID Channel Sultan Baru", "Ganti Channel Sultan"))
    @discord.ui.button(label="Channel Reputation", style=discord.ButtonStyle.success, emoji="⭐")
    async def c9(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_reputation", "ID Channel Reputation Baru", "Ganti Channel Reputation"))
    @discord.ui.button(label="Channel Vouch", style=discord.ButtonStyle.success, emoji="🧾")
    async def c10(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_vouch", "ID Channel Vouch Baru", "Ganti Channel Vouch"))
    @discord.ui.button(label="Channel Pamer Ava", style=discord.ButtonStyle.success, emoji="✨")
    async def c11(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_pamer_ava", "ID Channel Pamer Ava Baru", "Ganti Channel Pamer Ava"))
    @discord.ui.button(label="Channel Rules", style=discord.ButtonStyle.danger, emoji="📜")
    async def c12(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_rules", "ID Channel Rules Baru", "Ganti Channel Rules"))
    @discord.ui.button(label="Channel Settings", style=discord.ButtonStyle.danger, emoji="⚙️")
    async def c13(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericChannelModal("ch_settings", "ID Channel Settings Baru", "Ganti Channel Settings"))
    @discord.ui.button(label="⬅️ Balik", style=discord.ButtonStyle.danger, emoji="⬅️")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())

# --- View: Edit Bot ---
class BotView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Ganti Nama Bot", style=discord.ButtonStyle.primary, emoji="🤖")
    async def b1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("bot_name", "Nama Bot Baru", "Ganti Nama Bot"))
    @discord.ui.button(label="Ganti Status Bot", style=discord.ButtonStyle.primary, emoji="🎮")
    async def b2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("bot_status", "Status Bot Baru", "Ganti Status Bot"))
    @discord.ui.button(label="Ganti Footer", style=discord.ButtonStyle.primary, emoji="📝")
    async def b3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("bot_footer", "Footer Baru", "Ganti Footer"))
    @discord.ui.button(label="Ganti Warna Utama", style=discord.ButtonStyle.secondary, emoji="🎨")
    async def b4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("bot_color", "Warna Hex (cth: 0x2B1A4D)", "Ganti Warna Utama"))
    @discord.ui.button(label="Ganti Warna Pricelist", style=discord.ButtonStyle.secondary, emoji="🎨")
    async def b5(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("bot_color_pricelist", "Warna Hex Pricelist", "Ganti Warna Pricelist"))
    @discord.ui.button(label="Ganti Warna Ticket", style=discord.ButtonStyle.secondary, emoji="🎨")
    async def b6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("bot_color_ticket", "Warna Hex Ticket", "Ganti Warna Ticket"))
    @discord.ui.button(label="Ganti Prefix", style=discord.ButtonStyle.success, emoji="❗")
    async def b7(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("bot_prefix", "Prefix Baru (cth: !)", "Ganti Prefix"))
    @discord.ui.button(label="Ganti Nama Role Verif", style=discord.ButtonStyle.success, emoji="✅")
    async def b8(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericSingleModal("verif_role_name", "Nama Role Verifikasi Baru", "Ganti Role Verif"))
    @discord.ui.button(label="Ganti Auto Delete Ticket", style=discord.ButtonStyle.success, emoji="⏱️")
    async def b9(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(GenericHargaModal("auto_delete_ticket", "Detik Auto Delete Ticket", "Ganti Auto Delete"))
    @discord.ui.button(label="⬅️ Balik", style=discord.ButtonStyle.danger, emoji="⬅️")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())

# --- View Utama Settings ---
class SettingsMainView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Fitur ON/OFF", style=discord.ButtonStyle.primary, emoji="🟢")
    async def m1(self, interaction: discord.Interaction, button: discord.ui.Button):
        e = discord.Embed(title="🟢 SETTING FITUR ON/OFF", description="Klik tombol di bawah untuk ON/OFF fitur!\n\nHijau = ON, Merah = OFF (dilihat dari panel utama)", color=0x00FF88)
        await interaction.response.edit_message(embed=e, view=FiturView())
    @discord.ui.button(label="Edit Teks", style=discord.ButtonStyle.primary, emoji="📝")
    async def m2(self, interaction: discord.Interaction, button: discord.ui.Button):
        e = discord.Embed(title="📝 EDIT TEKS", description="Ganti semua teks Welcome, Goodbye, Ticket, Verifikasi, dll dari sini!", color=0x00AAFF)
        await interaction.response.edit_message(embed=e, view=TeksView())
    @discord.ui.button(label="Edit Harga", style=discord.ButtonStyle.primary, emoji="💰")
    async def m3(self, interaction: discord.Interaction, button: discord.ui.Button):
        e = discord.Embed(title="💰 EDIT HARGA 12 JUALAN", description="Ganti semua harga dari sini! Setelah ganti, ketik `/setup-pricelist` lagi biar ke-update!", color=0xFFD700)
        await interaction.response.edit_message(embed=e, view=HargaView())
    @discord.ui.button(label="Edit Gambar", style=discord.ButtonStyle.secondary, emoji="🖼️")
    async def m4(self, interaction: discord.Interaction, button: discord.ui.Button):
        e = discord.Embed(title="🖼️ EDIT GAMBAR & QRIS", description="Ganti Banner, QRIS, File Welcome/Goodbye, Warna Card dari sini!", color=0xFF00FF)
        await interaction.response.edit_message(embed=e, view=GambarView())
    @discord.ui.button(label="Edit Channel", style=discord.ButtonStyle.secondary, emoji="📂")
    async def m5(self, interaction: discord.Interaction, button: discord.ui.Button):
        e = discord.Embed(title="📂 EDIT CHANNEL ID", description="Pindahin panel ke channel lain tanpa buka kode! Isi ID channel baru!", color=0x9B59B6)
        await interaction.response.edit_message(embed=e, view=ChannelView())
    @discord.ui.button(label="Edit Bot", style=discord.ButtonStyle.success, emoji="🤖")
    async def m6(self, interaction: discord.Interaction, button: discord.ui.Button):
        e = discord.Embed(title="🤖 EDIT BOT", description="Ganti Nama Bot, Status, Warna, Prefix, Footer dari sini!", color=0x00FF88)
        await interaction.response.edit_message(embed=e, view=BotView())
    @discord.ui.button(label="Maintenance ON/OFF", style=discord.ButtonStyle.danger, emoji="🔧")
    async def m7(self, interaction: discord.Interaction, button: discord.ui.Button):
        BOT_SETTINGS["maintenance"] = not BOT_SETTINGS.get("maintenance", False)
        save_settings()
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())
    @discord.ui.button(label="Refresh", style=discord.ButtonStyle.secondary, emoji="🔄")
    async def m8(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.edit_message(embed=settings_main_embed(interaction), view=SettingsMainView())
    @discord.ui.button(label="Lihat Semua Setting", style=discord.ButtonStyle.secondary, emoji="👀")
    async def m9(self, interaction: discord.Interaction, button: discord.ui.Button):
        s = BOT_SETTINGS
        text = "**📋 SEMUA SETTING MZKIX:**\n\n"
        text += f"**Fitur:** Welcome {on_off(s.get('welcome_on'))} | Goodbye {on_off(s.get('goodbye_on'))} | Ticket {on_off(s.get('ticket_on'))} | Maintenance {on_off(s.get('maintenance'))}\n\n"
        text += f"**Bot:** {s.get('bot_name')} | Status: {s.get('bot_status')} | Prefix: {s.get('bot_prefix')}\n\n"
        text += f"**Harga Visend:** 100={fmt_rp(s.get('harga_visend_100'))} | 500={fmt_rp(s.get('harga_visend_500'))} | 1000={fmt_rp(s.get('harga_visend_1000'))}\n"
        text += f"**Harga Vilog:** 100={fmt_rp(s.get('harga_vilog_100'))} | 500={fmt_rp(s.get('harga_vilog_500'))} | 1000={fmt_rp(s.get('harga_vilog_1000'))}\n"
        text += f"**Harga Bot:** Simple={fmt_rp(s.get('harga_bot_simple'))} | Full={fmt_rp(s.get('harga_bot_full'))}\n"
        text += f"**Harga Hosting:** 1Bln={fmt_rp(s.get('harga_hosting_1'))} | 3Bln={fmt_rp(s.get('harga_hosting_3'))}\n\n"
        text += f"**Channel:** Welcome <#{s.get('ch_welcome')}> | Ticket <#{s.get('ch_ticket')}> | Pamer Ava <#{s.get('ch_pamer_ava')}>\n"
        await interaction.response.send_message(text, ephemeral=True)
    @discord.ui.button(label="Reset Semua Setting", style=discord.ButtonStyle.danger, emoji="⚠️")
    async def m10(self, interaction: discord.Interaction, button: discord.ui.Button):
        global BOT_SETTINGS
        BOT_SETTINGS = DEFAULT_SETTINGS.copy()
        save_settings()
        await interaction.response.send_message("⚠️ Semua setting di-reset ke default! Ketik `/setup-settings` lagi!", ephemeral=True)
    @discord.ui.button(label="Kirim Semua Panel", style=discord.ButtonStyle.success, emoji="🚀")
    async def m11(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("⏳ Mengirim semua panel... Ketik `/setup-all` `/setup-pricelist` `/setup-ticket` `/setup-pamer-ava` untuk kirim ulang!", ephemeral=True)

@bot.tree.command(name="setup-settings", description="Kirim Panel Setting Bot Super Lengkap (Admin)")
async def setup_settings(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    ch = get_ch("ch_settings")
    await ch.send(embed=settings_main_embed(interaction), view=SettingsMainView())
    await interaction.response.send_message(f"✅ Panel Setting Super Lengkap dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="settings", description="Buka Panel Setting (Admin)")
async def settings_cmd(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    await interaction.response.send_message(embed=settings_main_embed(interaction), view=SettingsMainView(), ephemeral=True)

# ============================================================================
# BAGIAN 10 - CONTROL PANEL
# ============================================================================
class EditPanelModal(discord.ui.Modal):
    def __init__(self, key):
        self.key = key
        cfg = PANEL_CONFIG[key]
        super().__init__(title=f"Edit Panel: {cfg['title']}")
        self.judul = discord.ui.TextInput(label="Judul Panel", default=cfg['title'], required=True, max_length=100)
        self.deskripsi = discord.ui.TextInput(label="Deskripsi Panel", default=cfg['desc'], required=True, style=discord.TextStyle.paragraph, max_length=1000)
        self.banner = discord.ui.TextInput(label="Link Banner (Opsional)", placeholder="https://i.imgur.com/xxx.png", required=False)
        self.warna = discord.ui.TextInput(label="Warna Hex (cth: 0xFFD700)", placeholder="0x0A1228", required=False)
        self.add_item(self.judul)
        self.add_item(self.deskripsi)
        self.add_item(self.banner)
        self.add_item(self.warna)
    async def on_submit(self, interaction: discord.Interaction):
        cfg = PANEL_CONFIG[self.key]
        cfg['title'] = self.judul.value
        cfg['desc'] = self.deskripsi.value
        if self.banner.value:
            cfg['banner'] = self.banner.value
        try:
            warna = int(self.warna.value, 16) if self.warna.value else 0x0A1228
        except:
            warna = 0x0A1228
        embed = discord.Embed(title=self.judul.value, description=self.deskripsi.value, color=warna)
        embed.set_author(name=BOT_SETTINGS.get("bot_name", "MZKIX"), icon_url=interaction.guild.me.display_avatar.url)
        if self.banner.value:
            embed.set_image(url=self.banner.value)
        embed.set_footer(text=BOT_SETTINGS.get("bot_footer", "MZKIX"))
        channel_id = BOT_SETTINGS.get(cfg['channel'], 0)
        channel = interaction.guild.get_channel(channel_id)
        found = False
        async for msg in channel.history(limit=20):
            if msg.author == interaction.client.user and msg.embeds:
                await msg.edit(embed=embed)
                found = True
                break
        if not found:
            await channel.send(embed=embed)
        await interaction.response.send_message(f"✅ Panel **{self.key}** berhasil di-update di {channel.mention}!", ephemeral=True)

class PanelSelect(discord.ui.Select):
    def __init__(self):
        options = [discord.SelectOption(label="Welcome", value="welcome", emoji="👋"), discord.SelectOption(label="Goodbye", value="goodbye", emoji="👋"), discord.SelectOption(label="Verifikasi", value="verifikasi", emoji="✅"), discord.SelectOption(label="Ambil Role", value="role", emoji="🎭"), discord.SelectOption(label="Pricelist", value="pricelist", emoji="🛒"), discord.SelectOption(label="Open Ticket", value="ticket", emoji="🎫"), discord.SelectOption(label="Ticket Logs", value="logs", emoji="📋"), discord.SelectOption(label="Top Sultan", value="sultan", emoji="👑"), discord.SelectOption(label="Reputation", value="reputation", emoji="⭐"), discord.SelectOption(label="Vouch", value="vouch", emoji="🧾"), discord.SelectOption(label="Pamer Ava", value="pamer-ava", emoji="✨"), discord.SelectOption(label="Setting Bot", value="settings", emoji="⚙️")]
        super().__init__(placeholder="Pilih Panel yang mau di-edit...", options=options, min_values=1, max_values=1)
    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_modal(EditPanelModal(self.values[0]))

class PanelControlView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PanelSelect())
    @discord.ui.button(label="Lihat Semua Panel", style=discord.ButtonStyle.primary, emoji="👀")
    async def lihat(self, interaction: discord.Interaction, button: discord.ui.Button):
        text = "**📋 Daftar Panel MZKIX:**\n\n"
        for k, v in PANEL_CONFIG.items():
            ch_id = BOT_SETTINGS.get(v['channel'], 0)
            ch = interaction.guild.get_channel(ch_id)
            text += f"• **{v['title']}** -> {ch.mention if ch else 'Ga ketemu'}\n"
        await interaction.response.send_message(text, ephemeral=True)
    @discord.ui.button(label="Ganti Channel Panel", style=discord.ButtonStyle.secondary, emoji="🔄")
    async def ganti_channel(self, interaction: discord.Interaction, button: discord.ui.Button):
        class GantiChannelModal(discord.ui.Modal, title="Ganti Channel Panel"):
            nama = discord.ui.TextInput(label="Nama Panel (welcome/ticket/vouch)", placeholder="vouch", required=True)
            channel_id = discord.ui.TextInput(label="ID Channel Baru", placeholder="1576401040511737866", required=True)
            async def on_submit(self, inter: discord.Interaction):
                key = self.nama.value.lower()
                if key not in PANEL_CONFIG:
                    await inter.response.send_message(f"Panel `{key}` ga ada!", ephemeral=True)
                    return
                try:
                    new_id = int(self.channel_id.value)
                except:
                    await inter.response.send_message("ID harus angka!", ephemeral=True)
                    return
                PANEL_CONFIG[key]['channel'] = new_id
                BOT_SETTINGS[PANEL_CONFIG[key]['channel']] = new_id
                save_settings()
                await inter.response.send_message(f"✅ Panel **{key}** sekarang pindah ke <#{new_id}>!", ephemeral=True)
        await interaction.response.send_modal(GantiChannelModal())

@bot.tree.command(name="panel", description="Control Panel MZKIX (Admin)")
async def panel_cmd(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Lu bukan admin!", ephemeral=True)
        return
    embed = mzkix_embed("🎛️ CONTROL PANEL MZKIX", "Edit semua panel langsung dari Discord!\n\n**Cara pake:**\n1. Pilih panel di dropdown bawah\n2. Isi Judul, Deskripsi, Banner, Warna baru\n3. Klik Submit -> Panel auto ke-update!", color=0xFFD700)
    await interaction.response.send_message(embed=embed, view=PanelControlView(), ephemeral=True)

@bot.tree.command(name="kirim-control-panel", description="Kirim Control Panel")
async def kirim_control(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Lu bukan admin!", ephemeral=True)
        return
    embed = mzkix_embed("🎛️ CONTROL PANEL MZKIX", "**Edit semua panel langsung dari Discord!**\n\n1. Pilih panel di dropdown bawah\n2. Isi Judul, Deskripsi, Banner, Warna baru\n3. Klik Submit -> Panel auto ke-update!", color=0xFFD700)
    target = get_ch("ch_control")
    await target.send(embed=embed, view=PanelControlView())
    await interaction.response.send_message(f"✅ Control Panel udah dikirim ke {target.mention}!", ephemeral=True)

@bot.tree.command(name="setup-all", description="Kirim SEMUA panel sekaligus (Admin)")
async def setup_all(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    await interaction.response.send_message("⏳ Mengirim semua panel...", ephemeral=True)
    ch_ver = get_ch("ch_verifikasi")
    e = discord.Embed(title="✅ VERIFIKASI MZKIX 🌟", description="Klik tombol di bawah untuk verifikasi dan masuk ke server!\n\nSetelah verifikasi, kamu bisa lihat semua channel!", color=0x00FF88)
    e.set_image(url=get_banner("banner_main"))
    await ch_ver.send(embed=e, view=VerifView())
    ch_role = get_ch("ch_role")
    e2 = discord.Embed(title="🎭 AMBIL ROLE MZKIX ✨", description="Klik tombol untuk ambil role sesuai kebutuhan kamu!", color=0x9B59B6)
    e2.set_image(url=get_banner("banner_main"))
    await ch_role.send(embed=e2, view=RoleView())
    await interaction.followup.send("✅ Verifikasi & Role dikirim! Lanjut ketik `/setup-pricelist` dan `/setup-ticket` ya!", ephemeral=True)

@bot.tree.command(name="test-welcome", description="Test Welcome (Admin)")
async def test_welcome(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    await interaction.response.send_message("⏳ Mengirim test welcome...", ephemeral=True)
    await on_member_join(interaction.user)

@bot.tree.command(name="test-goodbye", description="Test Goodbye (Admin)")
async def test_goodbye(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True)
        return
    await interaction.response.send_message("⏳ Mengirim test goodbye...", ephemeral=True)
    await on_member_remove(interaction.user)

# ============================================================================
# BAGIAN 11 - JALANKAN BOT
# ============================================================================
if __name__ == "__main__":
    bot.run(TOKEN)

# ============================================================================
# AKHIR KODE - TOTAL 1000+ BARIS
# Setelah deploy, ketik di Discord:
# /setup-settings -> Panel Setting Super Lengkap
# /setup-all -> Verifikasi + Role
# /setup-pricelist -> Pricelist (harga dari settings)
# /setup-ticket -> Ticket
# /setup-pamer-ava -> Pamer Ava
# /kirim-control-panel -> Control Panel
# Semua setting selanjutnya cukup dari Discord, ga perlu buka GitHub lagi!
# ============================================================================
