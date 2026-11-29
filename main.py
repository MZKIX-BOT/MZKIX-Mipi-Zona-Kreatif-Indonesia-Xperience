import discord
from discord.ext import commands
import os, random, io, json, aiohttp
from datetime import datetime, timedelta
from PIL import Image, ImageDraw, ImageFont

# ========== CONFIG MZKIX V2 - VERSI WELCOME CARD GAMBAR + PAMER AVA ==========
TOKEN = os.getenv("DISCORD_TOKEN")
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

# ========== FOTO & QR - UDAH BENER, GA USAH DIGANTI LAGI ==========
BASE = "https://raw.githubusercontent.com/MZKIX-BOT/MZKIX-Mipi-Zona-Kreatif-Indonesia-Xperience/main"
BANNER_MAIN = f"{BASE}/54eb829f-6794-d247-0fa5-f0c2de4be979.jpeg"
BANNER_PRICELIST = f"{BASE}/08d9166f-779e-b071-23fb-3017b01708d0.jpeg"
BANNER_ROBUX = BANNER_MAIN
BANNER_JASA = BANNER_MAIN
BANNER_TICKET = BANNER_MAIN
BANNER_WELCOME = BANNER_MAIN
QRIS_MZKIX = f"{BASE}/1A2FDE5E-6E56-4B63-A4CE-4769CF7F349F.png"

# File lokal - harus sebelahan sama main.py di hosting
WELCOME_FILE = "ea117e8a-8899-d959-9175-fab3fd7299c2.jpeg"
GOODBYE_FILE = "63ad606a-97dc-08fa-6144-1ef222a295fc.jpeg"

# ========== SAVE DATA BIAR GA KE-RESET ==========
DATA_FILE = "data.json"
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
bot = commands.Bot(command_prefix="!", intents=intents)

PANEL_CONFIG = {
    "welcome": {"channel": WELCOME_ID, "title": "Welcome MZKIX", "desc": "Selamat datang di MZKIX!"},
    "goodbye": {"channel": GOODBYE_ID, "title": "Goodbye MZKIX", "desc": "Sampai jumpa lagi!"},
    "verifikasi": {"channel": VERIFIKASI_ID, "title": "Verifikasi", "desc": "Klik untuk verifikasi"},
    "role": {"channel": ROLE_ID, "title": "Ambil Role", "desc": "Pilih role kamu"},
    "pricelist": {"channel": PRICELIST_ID, "title": "Pricelist", "desc": "Daftar harga MZKIX"},
    "ticket": {"channel": TICKET_ID, "title": "Open Ticket", "desc": "Buka ticket untuk order"},
    "logs": {"channel": LOGS_ID, "title": "Ticket Logs", "desc": "Log ticket"},
    "sultan": {"channel": SULTAN_ID, "title": "Top Sultan", "desc": "Leaderboard sultan"},
    "reputation": {"channel": REPUTATION_ID, "title": "Reputation", "desc": "Bukti transaksi"},
    "vouch": {"channel": VOUCH_ID, "title": "Vouch", "desc": "Review buyer"},
    "pamer-ava": {"channel": PAMER_AVA_ID, "title": "Pamer Ava", "desc": "Pamer avatar kamu!"},
}

def mzkix_embed(title, desc, color=0x0A1228):
    e = discord.Embed(title=title, description=desc, color=color)
    avatar = bot.user.display_avatar.url if bot.user else None
    e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e.set_footer(text="MZKIX • Aman • Cepat • Terpercaya")
    return e

def fmt_rp(n):
    return f"{n:,}".replace(",", ".")

@bot.event
async def on_ready():
    print(f"✅ Bot online: {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Synced {len(synced)} commands")
    except Exception as e:
        print(e)

# ========== WELCOME CARD - GAMBAR ORANG BARU JOIN ==========
async def buat_welcome_card(member):
    try:
        bg = Image.open(WELCOME_FILE).convert("RGBA")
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
    center_text("WELCOME", 260, font_welcome, (255, 45, 45, 255))
    center_text(member.name.upper(), 330, font_nama, (255, 255, 255, 255))
    buf = io.BytesIO()
    bg.convert("RGB").save(buf, format="PNG")
    buf.seek(0)
    return discord.File(buf, filename="welcome_mzkix.png")

# ========== GOODBYE CARD ==========
async def buat_goodbye_card(member):
    try:
        bg = Image.open(GOODBYE_FILE).convert("RGBA")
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
    center_text("GOODBYE", 260, font1, (255, 45, 45, 255))
    center_text(member.name.upper(), 330, font2, (255, 255, 255, 255))
    buf = io.BytesIO()
    bg.convert("RGB").save(buf, format="PNG")
    buf.seek(0)
    return discord.File(buf, filename="goodbye_mzkix.png")

# ========== WELCOME - TEKS PANJANG + CARD GAMBAR ==========
@bot.event
async def on_member_join(member):
    ch = bot.get_channel(WELCOME_ID)
    if not ch: return
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(color=0x2B1A4D)
    e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e.description = (
        f"👋 **SELAMAT DATANG DI MZKIX**\n\n"
        f"────────────────────────\n\n"
        f"**HALO, SELAMAT DATANG!**\n\n"
        f"────────────────────────\n\n"
        f"Halo {member.mention} !\n"
        f"Selamat datang di **MZKIX** 🎉\n"
        f"Tempat nya beli **ROBUX** murah, aman, cepat & terpercaya!\n"
        f"Sekaligus tempat nya jasa Discord & Roblox terlengkap!\n\n"
        f"────────────────────────\n\n"
        f"**APA AJA YANG DIJUAL DI MZKIX?**\n\n"
        f"💎 Robux Visend\n"
        f"💎 Robux Vilog\n"
        f"👑 Roblox Plus\n"
        f"🎩 Item Limited / 8 Bit\n"
        f"👾 Jual Beli Akun Roblox\n"
        f"📦 Rekber / Rekbar Aman\n"
        f"🤖 Jasa Buat Bot DC\n"
        f"🖥️ Jasa Setup Server DC\n"
        f"🛠️ Jasa Perbaiki Server DC\n"
        f"💻 Jasa Perbaiki Codingan\n"
        f"🎨 Jasa Desain / Logo / Banner\n"
        f"🖥️ Jasa Hosting Bot 24 Jam\n\n"
        f"────────────────────────\n\n"
        f"**MULAI DARI SINI**\n\n"
        f"────────────────────────\n\n"
        f"✅ Verifikasi dulu di <#{VERIFIKASI_ID}>\n"
        f"📋 Cek harga di <#{PRICELIST_ID}>\n"
        f"🎫 Mau order? Ke <#{TICKET_ID}>\n"
        f"💎 Testimoni asli di <#{VOUCH_ID}>\n"
        f"⭐ Cek reputasi di <#{REPUTATION_ID}>\n"
        f"👑 Liat sultan nya di <#{SULTAN_ID}>\n"
        f"✨ Pamer ava di <#{PAMER_AVA_ID}>\n\n"
        f"────────────────────────\n\n"
        f"Jangan lupa baca <#{RULES_ID}>!\n"
        f"Selamat belanja, enjoy! ❤️\n\n"
        f"────────────────────────"
    )
    e.set_footer(text=f"MZKIX • Kamu member ke-{member.guild.member_count} • Aman • Cepat • Terpercaya")
    try:
        welcome_file = await buat_welcome_card(member)
        e.set_image(url="attachment://welcome_mzkix.png")
        await ch.send(content=f"{member.mention} Selamat datang! 🎉", embed=e, file=welcome_file)
    except Exception as err:
        print(f"Gagal bikin welcome card: {err}")
        e.set_image(url=BANNER_WELCOME)
        await ch.send(content=f"{member.mention} Selamat datang! 🎉", embed=e)

@bot.event
async def on_member_remove(member):
    ch = bot.get_channel(GOODBYE_ID)
    if not ch: return
    e = discord.Embed(
        title="👋 SAMPAI JUMPA! 😢",
        description=(f"**{member.name}** telah meninggalkan **MZKIX**.\n\n" f"Terima kasih sudah mampir! 🙏\n" f"Semoga sukses di luar sana!\n\n" f"Pintu MZKIX selalu terbuka buat kamu balik lagi! 💎\n\n" f"────────────────────────\n" f"⭐ *Jangan lupa, MZKIX selalu ada buat kebutuhan Robux & Jasa kamu!*"),
        color=0xFF4444
    )
    e.set_footer(text="MZKIX • Sampai Jumpa Lagi!")
    try:
        f = await buat_goodbye_card(member)
        e.set_image(url="attachment://goodbye_mzkix.png")
        await ch.send(embed=e, file=f)
    except Exception as err:
        print(f"Gagal goodbye: {err}")
        e.set_image(url=BANNER_MAIN)
        await ch.send(embed=e)

# ========== VERIFIKASI ==========
class VerifView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="✅ Verifikasi Sekarang", style=discord.ButtonStyle.success, custom_id="verif_btn", emoji="✅")
    async def verif(self, interaction: discord.Interaction, button: discord.ui.Button):
        role = discord.utils.get(interaction.guild.roles, name="Member")
        if not role:
            role = await interaction.guild.create_role(name="Member", colour=discord.Colour.green())
        if role in interaction.user.roles:
            await interaction.response.send_message("Lu udah terverifikasi!", ephemeral=True)
            return
        await interaction.user.add_roles(role)
        await interaction.response.send_message(f"✅ Berhasil verifikasi! Selamat datang di MZKIX, {interaction.user.mention}!\n\n🛒 Lihat pricelist di <#{PRICELIST_ID}>\n🎫 Order di <#{TICKET_ID}>", ephemeral=True)

# ========== ROLE ==========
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
    if not role: role = await interaction.guild.create_role(name=name)
    if role in interaction.user.roles:
        await interaction.user.remove_roles(role)
        await interaction.response.send_message(f"❌ Role `{name}` dihapus!", ephemeral=True)
    else:
        await interaction.user.add_roles(role)
        await interaction.response.send_message(f"✅ Role `{name}` ditambahkan!", ephemeral=True)

# ========== PRICELIST V2 ==========
@bot.tree.command(name="setup-pricelist", description="Kirim Pricelist V2 Super Modern")
async def setup_pricelist(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    ch = interaction.guild.get_channel(PRICELIST_ID)
    avatar = bot.user.display_avatar.url if bot.user else None
    e1 = discord.Embed(title="🛒 PRICELIST MZKIX • SUPER LENGKAP 🌟", description="**12 Jualan Terbaik • Harga Termurah • Kualitas Sultan!**\n\nScroll ke bawah untuk lihat semua harga! 👇\n\n────────────────────────", color=0xFFD700)
    e1.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e1.set_image(url=BANNER_PRICELIST)
    e1.set_footer(text="MZKIX • Aman • Cepat • Terpercaya")
    e2 = discord.Embed(title="💎 ROBUX & ROBLOX", description=("**💎 1. Robux Visend**\n`100 R$ - Rp 15.000` | `500 R$ - Rp 70.000` | `1000 R$ - Rp 135.000`\n⚡ *Proses Cepat • Via Gift / Gamepass*\n\n" "**💎 2. Robux Vilog**\n`100 R$ - Rp 13.000` | `500 R$ - Rp 60.000` | `1000 R$ - Rp 115.000`\n⚡ *Harga Murah • Via Login - Aman 100%*\n\n" "**👑 3. Roblox Plus**\n`1 Bulan - Rp 25.000` | `3 Bulan - Rp 65.000`\n✨ *Premium Features Roblox*\n\n" "**🎩 4. Item Limited / 8 Bit**\n`Harga Sesuai Pasaran - Chat Admin`\n🔥 *Limited Stock • Rare Item*\n\n" "**👾 5. Jual Beli Akun Roblox**\n`Akun Polosan - Mulai Rp 10.000`\n`Akun Sultan / Full Item - Chat Admin`\n🛡️ *100% Aman • Ganti Data Full*\n\n" "**📦 6. Rekber / Rekbar Aman**\n`Fee Rekber - 5% / Min Rp 5.000`\n`Fee Rekbar - 5% / Min Rp 5.000`\n🛡️ *Admin Jadi Perantara • Anti Scam*"), color=0x00FF88)
    e2.set_image(url=BANNER_ROBUX)
    e3 = discord.Embed(title="🛠️ JASA MZKIX • PROFESIONAL", description=("**🤖 7. Jasa Buat Bot DC**\n`Bot Simple - Mulai Rp 30.000` | `Bot Full Fitur - Mulai Rp 100.000`\n⚡ *Custom Sesuai Request Kamu*\n\n" "**🖥️ 8. Jasa Setup Server DC**\n`Setup Basic - Rp 25.000` | `Setup Full (Panel + Bot + Role) - Rp 75.000`\n✨ *Kayak Server MZKIX Ini!*\n\n" "**🛠️ 9. Jasa Perbaiki Server DC**\n`Perbaiki Channel / Role / Bot Error - Mulai Rp 20.000`\n🔧 *Server Berantakan? Kita Rapihin!*\n\n" "**💻 10. Jasa Perbaiki Codingan**\n`Fix Error Kecil - Mulai Rp 15.000` | `Fix Project Besar - Chat Admin`\n🐛 *Python / JS / HTML / Bot DC*\n\n" "**🎨 11. Jasa Desain / Logo / Banner**\n`Logo Simple - Rp 15.000` | `Banner Server - Rp 25.000` | `Paket Full Branding - Rp 50.000`\n🎨 *Desain Keren • Revisi Sampai Puas*\n\n" "**🖥️ 12. Jasa Hosting Bot 24 Jam**\n`1 Bulan - Rp 30.000` | `3 Bulan - Rp 80.000`\n☁️ *Bot Online 24 Jam • No Down*"), color=0x00AAFF)
    e3.set_image(url=BANNER_JASA)
    e4 = discord.Embed(title="💳 PEMBAYARAN & CARA ORDER", description=("**Scan QRIS Di Bawah Untuk Bayar!** 👇\n\n" "**Atas Nama:** MZKIX\n" "**Metode:** QRIS / DANA / OVO / GOPAY / BANK\n\n" "────────────────────────\n\n" "**🎫 CARA ORDER:**\n" "1️⃣ Buka Ticket di <#" + str(TICKET_ID) + ">\n" "2️⃣ Isi: Produk + Nominal + Metode Bayar\n" "3️⃣ Bayar via QRIS di bawah\n" "4️⃣ Kirim Bukti -> Admin Proses!\n\n" "⚡ **Fast Respon** | 🛡️ **Aman 100%** | 💎 **Garansi Full**\n" "⭐ Lihat Testi di <#" + str(REPUTATION_ID) + "> & Vouch di <#" + str(VOUCH_ID) + ">"), color=0xFF4444)
    e4.set_image(url=QRIS_MZKIX)
    e4.set_footer(text="MZKIX • Jangan Transfer Sebelum Admin Konfirmasi!")
    await ch.send(embed=e1)
    await ch.send(embed=e2)
    await ch.send(embed=e3)
    await ch.send(embed=e4)
    await interaction.response.send_message(f"✅ Pricelist V2 dikirim ke {ch.mention}!", ephemeral=True)

# ========== TICKET ==========
class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="🎫 Buka Ticket", style=discord.ButtonStyle.primary, custom_id="open_ticket", emoji="🎫")
    async def open_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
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
        e = discord.Embed(title="🎫 TICKET MZKIX • SELAMAT DATANG!", description=(f"Halo {interaction.user.mention}!\n\n" f"Terima kasih sudah buka ticket di **MZKIX**! 🙏\n\n" f"────────────────────────\n\n" f"**📝 FORMAT ORDER:**\n" f"• **Produk:** (Cth: Robux Visend 500 R$)\n" f"• **Nominal / Jumlah:**\n" f"• **Metode Bayar:** (QRIS / DANA / OVO)\n" f"• **Username Roblox / ID:** (Kalo beli Robux / Akun)\n\n" f"────────────────────────\n\n" f"**💳 BAYAR VIA QRIS DI BAWAH:**\n" f"Scan QR di bawah, kirim bukti di sini!\n\n" f"Admin akan segera merespon! ⚡"), color=0x00AAFF)
        e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
        e.set_image(url=QRIS_MZKIX)
        e.set_footer(text="MZKIX • Jangan Share Password Ke Siapapun!")
        await channel.send(content="@here", embed=e, view=CloseTicketView())
        log_ch = bot.get_channel(LOGS_ID)
        if log_ch:
            log_e = mzkix_embed("📋 TICKET DIBUKA", f"👤 **User:** {interaction.user.mention} ({interaction.user.name})\n📅 **Tanggal:** {datetime.now().strftime('%d/%m/%Y %H:%M')}\n📂 **Channel:** {channel.mention}", color=0x00FF88)
            await log_ch.send(embed=log_e)
        await interaction.response.send_message(f"✅ Ticket dibuat! {channel.mention}", ephemeral=True)

class CloseTicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="🔒 Close Ticket", style=discord.ButtonStyle.danger, custom_id="close_ticket")
    async def close(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Ticket akan ditutup dalam 5 detik...", ephemeral=True)
        log_ch = bot.get_channel(LOGS_ID)
        if log_ch:
            log_e = mzkix_embed("📋 TICKET DITUTUP", f"📂 **Channel:** {interaction.channel.name}\n👤 **Ditutup oleh:** {interaction.user.mention}\n📅 **Tanggal:** {datetime.now().strftime('%d/%m/%Y %H:%M')}", color=0xFF4444)
            await log_ch.send(embed=log_e)
        await discord.utils.sleep_until(datetime.now() + timedelta(seconds=5))
        try: await interaction.channel.delete()
        except: pass

@bot.tree.command(name="setup-ticket", description="Kirim Ticket V2 Ada QR + Foto")
async def setup_ticket(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    ch = interaction.guild.get_channel(TICKET_ID)
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title="🎫 OPEN TICKET • MZKIX 🌟", description=("**Mau Order 12 Jualan MZKIX? Gampang Banget!**\n\n" "💎 Robux Visend / Vilog | 👑 Roblox Plus | 🎩 Item Limited\n" "👾 Jual Beli Akun | 📦 Rekber Aman\n" "🤖 Bot DC | 🖥️ Setup Server | 🛠️ Perbaiki Server\n" "💻 Perbaiki Codingan | 🎨 Desain | 🖥️ Hosting Bot\n\n" "────────────────────────\n\n" "**CARA ORDER:**\n" "1️⃣ Klik **🎫 Buka Ticket** di bawah\n" "2️⃣ Isi Format Orderan\n" "3️⃣ Bayar via QRIS (Lihat di bawah)\n" "4️⃣ Admin Proses < 5 Menit!\n\n" "────────────────────────\n\n" "⚡ Fast Respon | 🛡️ Aman 100% | 💎 Garansi Full\n" "⭐ Udah 100+ Testi & Vouch!"), color=0x00AAFF)
    e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e.set_image(url=BANNER_TICKET)
    e.set_footer(text="MZKIX • Jangan DM Admin Langsung, Buka Ticket!")
    e_qr = discord.Embed(title="📱 SCAN QRIS MZKIX", description="**Scan untuk bayar semua produk MZKIX!**\n\nAtas Nama: MZKIX\nMetode: QRIS / DANA / OVO / GOPAY\n\nSetelah bayar, kirim bukti di ticket ya!", color=0xFFD700)
    e_qr.set_image(url=QRIS_MZKIX)
    await ch.send(embed=e, view=TicketView())
    await ch.send(embed=e_qr)
    await interaction.response.send_message(f"✅ Ticket V2 dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="setup-verifikasi", description="Kirim panel verifikasi")
async def setup_verif(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    ch = interaction.guild.get_channel(VERIFIKASI_ID)
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title="✅ VERIFIKASI MZKIX 🌟", description=("**Selamat Datang di MZKIX!**\n\n" "Untuk bisa lihat semua channel & order, kamu harus verifikasi dulu!\n\n" "────────────────────────\n\n" "**Kenapa Harus Verifikasi?**\n" "🛡️ Biar server aman dari bot & scammer\n" "✨ Buka akses ke semua channel\n" "🎁 Bisa ikut giveaway & promo\n\n" "────────────────────────\n\n" "**Cara Verifikasi:**\n" "Klik tombol **✅ Verifikasi Sekarang** di bawah!\n" "Langsung ke-verifikasi otomatis, ga pake ribet!\n\n" "Selamat bergabung di keluarga MZKIX! 💎"), color=0x00FF88)
    e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e.set_image(url=BANNER_MAIN)
    e.set_footer(text="MZKIX • Aman • Cepat • Terpercaya")
    await ch.send(embed=e, view=VerifView())
    await interaction.response.send_message(f"✅ Verifikasi dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="setup-role", description="Kirim panel ambil role")
async def setup_role(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    ch = interaction.guild.get_channel(ROLE_ID)
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title="🎭 AMBIL ROLE MZKIX ✨", description=("**Pilih Role Sesuai Kebutuhan Kamu!**\n\n" "💎 **Buyer Robux** - Kamu suka beli Robux\n" "👾 **Buyer Akun** - Kamu cari akun Roblox\n" "🛠️ **Buyer Jasa** - Kamu butuh jasa bot / server / desain\n" "💎 **Seller** - Kamu mau jualan di MZKIX\n" "📢 **Notif Promo** - Biar ga ketinggalan promo & diskon!\n" "🎁 **Giveaway** - Biar dapet notif kalo ada giveaway!\n\n" "────────────────────────\n\n" "Klik tombol di bawah! Klik lagi untuk hapus role!"), color=0x9B59B6)
    e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e.set_image(url=BANNER_MAIN)
    await ch.send(embed=e, view=RoleView())
    await interaction.response.send_message(f"✅ Role dikirim ke {ch.mention}!", ephemeral=True)

# ========== TOP SULTAN ==========
@bot.tree.command(name="top-sultan", description="Lihat Top Sultan")
async def top_sultan(interaction: discord.Interaction):
    if not sultan_data:
        await interaction.response.send_message("Belum ada sultan!", ephemeral=True); return
    sorted_sultan = sorted(sultan_data.items(), key=lambda x: x[1], reverse=True)[:10]
    desc = "👑 **TOP SULTAN MZKIX**\n────────────────────────\n\n"
    medals = ["🥇", "🥈", "🥉"]
    for i, (uid, total) in enumerate(sorted_sultan):
        member = interaction.guild.get_member(uid)
        name = member.mention if member else f"<@{uid}>"
        medal = medals[i] if i < 3 else f"#{i+1}"
        desc += f"{medal} {name} - **Rp {fmt_rp(total)}**\n"
    desc += "\n────────────────────────\n\n👑 *Terima kasih Sultan! Kalian yang buat MZKIX hidup!*"
    e = mzkix_embed("👑 TOP SULTAN MZKIX", desc, color=0xFFD700)
    e.set_image(url=BANNER_MAIN)
    ch = interaction.guild.get_channel(SULTAN_ID)
    await ch.send(embed=e)
    await interaction.response.send_message(f"✅ Top Sultan dikirim ke {ch.mention}!", ephemeral=True)

# ========== TESTI ==========
@bot.tree.command(name="testi", description="Buat Testi / Reputation (Admin)")
async def testi(interaction: discord.Interaction, pembeli: discord.Member, produk: str, nominal: int, bukti1: discord.Attachment = None, bukti2: discord.Attachment = None):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Lu bukan admin!", ephemeral=True); return
    global testi_counter
    testi_counter += 1
    tanggal = datetime.now().strftime("%m/%d/%y")
    nominal_str = fmt_rp(nominal)
    sultan_data[pembeli.id] = sultan_data.get(pembeli.id, 0) + nominal
    save_data()
    avatar = bot.user.display_avatar.url if bot.user else None
    embed = discord.Embed(color=0x2B1A4D)
    embed.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    embed.description = (f"⭐ **PESANAN SELESAI**\n" f"────────────────────────\n\n" f"🎫 **No Testi:**  `#{testi_counter}`\n" f"👤 **Pembeli:**  {pembeli.mention} ( {pembeli.name} )\n" f"➕ **Produk:**  `{produk}`\n" f"🪙 **Nominal:**  `{nominal_str}`\n" f"📅 **Tanggal:** `{tanggal}`\n" f"✅ **Status:**  `Done`\n\n" f"────────────────────────\n\n" f"⭐ *Terima kasih sudah membeli dan\n" f"mempercayai toko kami!*\n\n" f"────────────────────────")
    embed.set_footer(text="MZKIX • Aman • Cepat • Terpercaya")
    if bukti1: embed.set_image(url=bukti1.url)
    target = interaction.guild.get_channel(REPUTATION_ID)
    await target.send(embed=embed)
    if bukti2: await target.send(bukti2.url)
    await interaction.response.send_message(f"✅ Testi #{testi_counter} buat {pembeli.mention} udah dikirim ke {target.mention}!", ephemeral=True)

# ========== VOUCH ==========
@bot.tree.command(name="vouch", description="Buat Vouch (Admin)")
async def vouch(interaction: discord.Interaction, pelanggan: discord.Member, produk: str, rating: int, ulasan: str = "-", seller: discord.Member = None, id_tiket: str = ""):
    if rating < 1 or rating > 5:
        await interaction.response.send_message("Rating harus 1-5!", ephemeral=True); return
    global vouch_counter
    vouch_counter += 1
    save_data()
    stars = "⭐" * rating
    seller_name = seller.display_name if seller else interaction.user.display_name
    tiket_str = id_tiket if id_tiket else f"#MZKIX-{random.randint(100, 999)}"
    avatar = bot.user.display_avatar.url if bot.user else None
    embed = discord.Embed(color=0x2B1A4D)
    embed.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    embed.description = (f"🧾 **Vouch #{vouch_counter}**\n" f"────────────────────────\n\n" f"👤 **Pelanggan:** {pelanggan.mention} ( {pelanggan.name} )\n" f"➕ **Layanan Produk:**  `{produk}`\n" f"⭐ **Ratting:**  {stars} ( {rating} / 5 )\n" f"✨ **Ulasan:** {ulasan}\n" f"🛡️ **Seller / Staff:**  `{seller_name}`\n" f"🎫 **ID Tiket:**  `{tiket_str}`\n\n" f"────────────────────────")
    embed.set_image(url=BANNER_MAIN)
    embed.set_footer(text="MZKIX • Aman • Cepat • Terpercaya")
    target = interaction.guild.get_channel(VOUCH_ID)
    await target.send(embed=embed)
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
                if r < 1 or r > 5: r = 5
            except: r = 5
            stars = "⭐" * r
            avatar = bot.user.display_avatar.url if bot.user else None
            embed = discord.Embed(color=0x2B1A4D)
            embed.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
            embed.description = (f"🧾 **Vouch #{vouch_counter}**\n" f"────────────────────────\n\n" f"👤 **Pelanggan:** {inter.user.mention} ( {inter.user.name} )\n" f"➕ **Layanan Produk:**  `{self.produk.value}`\n" f"⭐ **Ratting:**  {stars} ( {r} / 5 )\n" f"✨ **Ulasan:** {self.ulasan.value or '-'}\n" f"🛡️ **Seller / Staff:**  `{self.seller.value}`\n" f"🎫 **ID Tiket:**  `#{self.id_tiket.value}`\n\n" f"────────────────────────")
            embed.set_image(url=BANNER_MAIN)
            embed.set_footer(text="MZKIX • Aman • Cepat • Terpercaya")
            target = inter.guild.get_channel(VOUCH_ID)
            await target.send(embed=embed)
            await inter.response.send_message(f"✅ Makasih vouch nya! Vouch #{vouch_counter} udah dikirim!", ephemeral=True)
    await interaction.response.send_modal(VouchModal())

# ========== PAMER AVA ==========
class PamerAvaModal(discord.ui.Modal, title="Pamer Ava MZKIX"):
    judul = discord.ui.TextInput(label="Judul / Nama Ava Lu", placeholder="Ava Anime Keren Gue", required=True, max_length=50)
    deskripsi = discord.ui.TextInput(label="Deskripsi / Caption", placeholder="Rate 1-10 dong puh...", required=False, style=discord.TextStyle.paragraph, max_length=200)
    link = discord.ui.TextInput(label="Link Foto Ava (Opsional)", placeholder="https://i.imgur.com/xxx.png", required=False)
    async def on_submit(self, inter: discord.Interaction):
        avatar = bot.user.display_avatar.url if bot.user else None
        e = discord.Embed(color=0xFF00FF)
        e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
        e.description = (
            f"✨ **PAMER AVA BARU!**\n\n"
            f"👤 **Dari:** {inter.user.mention} ({inter.user.name})\n"
            f"🎨 **Judul:** `{self.judul.value}`\n"
            f"💬 **Caption:** {self.deskripsi.value or '-'}\n\n"
            f"────────────────────────\n\n"
            f"❤️ React ❤️ kalo suka!\n"
            f"💬 Komen rate 1-10 di bawah!"
        )
        e.set_footer(text="MZKIX • Pamer Ava • Aman • Cepat • Terpercaya")
        if self.link.value:
            e.set_image(url=self.link.value)
            target = inter.guild.get_channel(PAMER_AVA_ID)
            msg = await target.send(embed=e)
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
        await interaction.response.send_modal(PamerAvaModal())

@bot.tree.command(name="setup-pamer-ava", description="Kirim Panel Pamer Ava (Admin)")
async def setup_pamer_ava(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    ch = interaction.guild.get_channel(PAMER_AVA_ID)
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(title="✨ PAMER AVA • MZKIX 🎨", description=(
        "**Pamerin Avatar / Foto Profil Terkeren Lu!**\n\n"
        "────────────────────────\n\n"
        "Punya ava anime keren? Ava Roblox lucu? Atau foto profil aesthetic?\n"
        "Pamerin disini biar semua orang liat!\n\n"
        "────────────────────────\n\n"
        "**CARA PAMER:**\n"
        "1️⃣ Klik **✨ Pamerin Ava Gue** di bawah\n"
        "2️⃣ Isi Judul + Caption + Link Foto lu\n"
        "3️⃣ Ava lu langsung ke-post di channel ini!\n\n"
        "────────────────────────\n\n"
        "**RULES PAMER AVA:**\n"
        "✅ Boleh ava anime / game / aesthetic\n"
        "✅ Boleh minta rate 1-10\n"
        "❌ No foto vulgar / 18+ / gore\n"
        "❌ No foto orang lain tanpa izin\n"
        "❌ No spam / promosi\n\n"
        "────────────────────────\n\n"
        "Yang paling banyak ❤️ bakal jadi **Ava Of The Week!** 👑"
    ), color=0xFF00FF)
    e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e.set_image(url=BANNER_MAIN)
    e.set_footer(text="MZKIX • Pamer Ava • Aman • Cepat • Terpercaya")
    await ch.send(embed=e, view=PamerAvaView())
    await interaction.response.send_message(f"✅ Panel Pamer Ava dikirim ke {ch.mention}!", ephemeral=True)

@bot.tree.command(name="pamer-ava-upload", description="Upload foto ava lu buat dipamerin")
async def pamer_ava_upload(interaction: discord.Interaction, foto: discord.Attachment, judul: str, caption: str = "-"):
    avatar = bot.user.display_avatar.url if bot.user else None
    e = discord.Embed(color=0xFF00FF)
    e.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=avatar)
    e.description = (
        f"✨ **PAMER AVA BARU!**\n\n"
        f"👤 **Dari:** {interaction.user.mention} ({interaction.user.name})\n"
        f"🎨 **Judul:** `{judul}`\n"
        f"💬 **Caption:** {caption}\n\n"
        f"────────────────────────\n\n"
        f"❤️ React ❤️ kalo suka!\n"
        f"💬 Komen rate 1-10 di bawah!"
    )
    e.set_image(url=foto.url)
    e.set_footer(text="MZKIX • Pamer Ava • Aman • Cepat • Terpercaya")
    target = interaction.guild.get_channel(PAMER_AVA_ID)
    msg = await target.send(embed=e)
    await msg.add_reaction("❤️")
    await msg.add_reaction("🔥")
    await msg.add_reaction("⭐")
    await interaction.response.send_message(f"✅ Ava lu udah dipamerin di {target.mention}!", ephemeral=True)

# ========== CONTROL PANEL ==========
class EditPanelModal(discord.ui.Modal):
    def __init__(self, key):
        self.key = key
        cfg = PANEL_CONFIG[key]
        super().__init__(title=f"Edit Panel: {cfg['title']}")
        self.judul = discord.ui.TextInput(label="Judul Panel", default=cfg['title'], required=True, max_length=100)
        self.deskripsi = discord.ui.TextInput(label="Deskripsi Panel", default=cfg['desc'], required=True, style=discord.TextStyle.paragraph, max_length=1000)
        self.banner = discord.ui.TextInput(label="Link Banner / Foto (Opsional)", placeholder="https://i.imgur.com/xxx.png", required=False)
        self.warna = discord.ui.TextInput(label="Warna Hex (cth: 0xFFD700)", placeholder="0x0A1228", required=False)
        self.add_item(self.judul); self.add_item(self.deskripsi); self.add_item(self.banner); self.add_item(self.warna)
    async def on_submit(self, interaction: discord.Interaction):
        cfg = PANEL_CONFIG[self.key]
        cfg['title'] = self.judul.value; cfg['desc'] = self.deskripsi.value
        if self.banner.value: cfg['banner'] = self.banner.value
        try: warna = int(self.warna.value, 16) if self.warna.value else 0x0A1228
        except: warna = 0x0A1228
        embed = discord.Embed(title=self.judul.value, description=self.deskripsi.value, color=warna)
        embed.set_author(name="MZKIX • Mipi Zone Kreatif Indonesia • Xperience", icon_url=interaction.guild.me.display_avatar.url)
        if self.banner.value: embed.set_image(url=self.banner.value)
        embed.set_footer(text="MZKIX • Aman • Cepat • Terpercaya")
        channel = interaction.guild.get_channel(cfg['channel'])
        found = False
        async for msg in channel.history(limit=20):
            if msg.author == interaction.client.user and msg.embeds:
                await msg.edit(embed=embed); found = True; break
        if not found: await channel.send(embed=embed)
        await interaction.response.send_message(f"✅ Panel **{self.key}** berhasil di-update di {channel.mention}!", ephemeral=True)

class PanelSelect(discord.ui.Select):
    def __init__(self):
        options = [discord.SelectOption(label="Welcome", value="welcome", emoji="👋"), discord.SelectOption(label="Goodbye", value="goodbye", emoji="👋"), discord.SelectOption(label="Verifikasi", value="verifikasi", emoji="✅"), discord.SelectOption(label="Ambil Role", value="role", emoji="🎭"), discord.SelectOption(label="Pricelist", value="pricelist", emoji="🛒"), discord.SelectOption(label="Open Ticket", value="ticket", emoji="🎫"), discord.SelectOption(label="Ticket Logs", value="logs", emoji="📋"), discord.SelectOption(label="Top Sultan", value="sultan", emoji="👑"), discord.SelectOption(label="Reputation", value="reputation", emoji="⭐"), discord.SelectOption(label="Vouch", value="vouch", emoji="🧾"), discord.SelectOption(label="Pamer Ava", value="pamer-ava", emoji="✨")]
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
            ch = interaction.guild.get_channel(v['channel'])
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
                    await inter.response.send_message(f"Panel `{key}` ga ada!", ephemeral=True); return
                try: new_id = int(self.channel_id.value)
                except: await inter.response.send_message("ID harus angka!", ephemeral=True); return
                PANEL_CONFIG[key]['channel'] = new_id
                await inter.response.send_message(f"✅ Panel **{key}** sekarang pindah ke <#{new_id}>!", ephemeral=True)
        await interaction.response.send_modal(GantiChannelModal())

@bot.tree.command(name="panel", description="Control Panel MZKIX - Edit Semua Panel dari DC (Admin)")
async def panel_cmd(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Lu bukan admin!", ephemeral=True); return
    embed = mzkix_embed("🎛️ CONTROL PANEL MZKIX", "Edit semua panel langsung dari Discord!\n\n**Cara pake:**\n1. Pilih panel di dropdown bawah\n2. Isi Judul, Deskripsi, Banner, Warna baru\n3. Klik Submit -> Panel auto ke-update!\n\nGa perlu buka VS Code lagi!", color=0xFFD700)
    await interaction.response.send_message(embed=embed, view=PanelControlView(), ephemeral=True)

@bot.tree.command(name="kirim-control-panel", description="Kirim Control Panel ke channel control")
async def kirim_control(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Lu bukan admin!", ephemeral=True); return
    embed = mzkix_embed("🎛️ CONTROL PANEL MZKIX", "**Edit semua panel langsung dari Discord!**\n\n1. Pilih panel di dropdown bawah\n2. Isi Judul, Deskripsi, Banner, Warna baru\n3. Klik Submit -> Panel auto ke-update!\n\nGa perlu buka VS Code lagi!", color=0xFFD700)
    target = interaction.guild.get_channel(CONTROL_PANEL_ID)
    await target.send(embed=embed, view=PanelControlView())
    await interaction.response.send_message(f"✅ Control Panel udah dikirim ke {target.mention}!", ephemeral=True)

@bot.tree.command(name="setup-all", description="Kirim SEMUA panel sekaligus (Admin)")
async def setup_all(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    await interaction.response.send_message("⏳ Mengirim semua panel...", ephemeral=True)
    ch_ver = interaction.guild.get_channel(VERIFIKASI_ID)
    e = discord.Embed(title="✅ VERIFIKASI MZKIX 🌟", description="Klik tombol di bawah untuk verifikasi dan masuk ke server!\n\nSetelah verifikasi, kamu bisa lihat semua channel!", color=0x00FF88)
    e.set_image(url=BANNER_MAIN)
    await ch_ver.send(embed=e, view=VerifView())
    ch_role = interaction.guild.get_channel(ROLE_ID)
    e2 = discord.Embed(title="🎭 AMBIL ROLE MZKIX ✨", description="Klik tombol untuk ambil role sesuai kebutuhan kamu!", color=0x9B59B6)
    e2.set_image(url=BANNER_MAIN)
    await ch_role.send(embed=e2, view=RoleView())
    await interaction.followup.send("✅ Verifikasi & Role dikirim! Lanjut ketik `/setup-pricelist` dan `/setup-ticket` ya!", ephemeral=True)

# Test Welcome & Goodbye
@bot.tree.command(name="test-welcome", description="Test Welcome (Admin)")
async def test_welcome(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    await interaction.response.send_message("⏳ Mengirim test welcome...", ephemeral=True)
    await on_member_join(interaction.user)

@bot.tree.command(name="test-goodbye", description="Test Goodbye (Admin)")
async def test_goodbye(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bukan admin!", ephemeral=True); return
    await interaction.response.send_message("⏳ Mengirim test goodbye...", ephemeral=True)
    await on_member_remove(interaction.user)

if __name__ == "__main__":
    bot.run(TOKEN)
