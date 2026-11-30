import discord
from discord.ext import commands, tasks
import os, random, io, json, aiohttp
from datetime import datetime, timedelta
from PIL import Image, ImageDraw, ImageFont
TOKEN=os.getenv("DISCORD_TOKEN")
IDS={"welcome":1576374365602316428,"goodbye":1576397641586180189,"verifikasi":1576391994849231009,"role":1576392129809227876,"pricelist":1576393187923071187,"ticket":1576393280751407245,"logs":1576401643644133447,"sultan":1576393755638890547,"reputation":1576400985868337255,"vouch":1576401040511737866,"control":1576373795147751487,"rules":1576373795147751484,"pamer_ava":1576398755815620619,"settings":1576373795147751487,"cek_ava":1576398755815620619}
BASE="https://raw.githubusercontent.com/MZKIX-BOT/MZKIX-Mipi-Zona-Kreatif-Indonesia-Xperience/main"
BANNER_MAIN=f"{BASE}/54eb829f-6794-d247-0fa5-f0c2de4be979.jpeg"
BANNER_PRICELIST=f"{BASE}/08d9166f-779e-b071-23fb-3017b01708d0.jpeg"
QRIS_MZKIX=f"{BASE}/1A2FDE5E-6E56-4B63-A4CE-4769CF7F349F.png"
WELCOME_FILE="ea117e8a-8899-d959-9175-fab3fd7299c2.jpeg"
GOODBYE_FILE="63ad606a-97dc-08fa-6144-1ef222a295fc.jpeg"
SETTINGS_FILE="settings.json"
DATA_FILE="data.json"
def parse_emoji(s, fallback="💎"):
    if not s: return fallback
    s=str(s).strip()
    if not s: return fallback
    try:
        if s.startswith("<") and s.endswith(">") and ":" in s: return discord.PartialEmoji.from_str(s)
        return s
    except: return fallback
def is_staff(m): return m.guild_permissions.administrator or m.guild_permissions.manage_messages
DEFAULT_SETTINGS={"welcome_on":True,"goodbye_on":True,"ticket_on":True,"verif_on":True,"role_on":True,"pricelist_on":True,"vouch_on":True,"testi_on":True,"sultan_on":True,"pamer_ava_on":True,"vouch_react":True,"pamer_ava_react":True,"maintenance":False,"maintenance_msg":"Bot lagi maintenance, coba lagi nanti ya!","bot_name":"MZKIX • Mipi Zone Kreatif Indonesia • Xperience","bot_status":"MZKIX • Aman • Cepat • Terpercaya","bot_footer":"MZKIX • Aman • Cepat • Terpercaya","bot_color":"0x2B1A4D","bot_color_pricelist":"0xFFD700","bot_color_ticket":"0x00AAFF","bot_color_welcome":"0x2B1A4D","bot_color_vouch":"0x2B1A4D","bot_prefix":"!","banner_main":BANNER_MAIN,"banner_pricelist":BANNER_PRICELIST,"banner_robux":BANNER_MAIN,"banner_jasa":BANNER_MAIN,"banner_ticket":BANNER_MAIN,"banner_welcome":BANNER_MAIN,"qris":QRIS_MZKIX,"welcome_file":WELCOME_FILE,"goodbye_file":GOODBYE_FILE,"ch_welcome":IDS["welcome"],"ch_goodbye":IDS["goodbye"],"ch_verifikasi":IDS["verifikasi"],"ch_role":IDS["role"],"ch_pricelist":IDS["pricelist"],"ch_ticket":IDS["ticket"],"ticket_category_id":1576392763132485805,"ch_logs":IDS["logs"],"ch_sultan":IDS["sultan"],"ch_reputation":IDS["reputation"],"ch_vouch":IDS["vouch"],"ch_control":IDS["control"],"ch_rules":IDS["rules"],"ch_pamer_ava":IDS["pamer_ava"],"ch_settings":IDS["settings"],"ch_cek_ava":IDS["cek_ava"],"cek_ava_msg_id":0,"pamer_ava_msg_id":0,"welcome_title":"SELAMAT DATANG DI MZKIX","welcome_hello":"HALO, SELAMAT DATANG!","welcome_desc":"Selamat datang di MZKIX! Tempat nya beli ROBUX murah, aman, cepat & terpercaya!","welcome_footer":"MZKIX • Kamu member ke-{count} • Aman • Cepat • Terpercaya","goodbye_title":"SAMPAI JUMPA!","goodbye_desc":"Terima kasih sudah mampir! Pintu MZKIX selalu terbuka buat kamu balik lagi!","verif_title":"VERIFIKASI MZKIX","verif_desc":"Untuk bisa lihat semua channel & order, kamu harus verifikasi dulu!","verif_role_name":"Member","role_title":"AMBIL ROLE MZKIX","role_desc":"Pilih Role Sesuai Kebutuhan Kamu!","ticket_title":"OPEN TICKET • MZKIX","ticket_desc":"Mau Order? Gampang Banget!","ticket_format":"Produk: | Nominal: | Metode Bayar:","ticket_welcome":"Terima kasih sudah buka ticket di MZKIX!","pamer_title":"PAMER AVA ROBLOX • MZKIX","pamer_desc":"Pamerin Avatar Roblox Terkeren Lu!","pamer_rules":"Boleh pamer ava apa aja | No spam","cek_ava_title":"CEK AVATAR ROBLOX • MZKIX","cek_ava_desc":"Cek avatar Roblox siapa aja, tanpa ribet!","vouch_title":"Vouch MZKIX","testi_title":"PESANAN SELESAI","sultan_title":"TOP SULTAN MZKIX","welcome_card_text":"WELCOME","goodbye_card_text":"GOODBYE","welcome_card_color":"255,45,45","auto_delete_ticket":5,"sultan_msg_id":0,"emoji_welcome":"👋","emoji_goodbye":"👋","emoji_verif":"✅","emoji_role":"🎭","emoji_pricelist":"🛒","emoji_ticket":"🎫","emoji_logs":"📋","emoji_sultan":"👑","emoji_reputation":"⭐","emoji_vouch":"🧾","emoji_pamer_ava":"✨","emoji_cek_ava":"🎮","emoji_settings":"⚙️","emoji_control":"🎛️","emoji_tutup":"🔒","emoji_klaim":"🛡️","emoji_done":"✅","emoji_buka_ticket":"🎫","emoji_pamer_btn":"✨","emoji_verif_btn":"✅","emoji_pricelist_btn":"🛒","visend_rate":150,"vilog_rate":130,"panel_titles":{"welcome":"SELAMAT DATANG DI MZKIX","goodbye":"SAMPAI JUMPA!","verifikasi":"VERIFIKASI MZKIX","role":"AMBIL ROLE MZKIX","pricelist":"PRICELIST MZKIX","ticket":"OPEN TICKET • MZKIX","logs":"TICKET LOGS","sultan":"TOP SULTAN MZKIX","reputation":"REPUTATION MZKIX","vouch":"VOUCH MZKIX","pamer_ava":"PAMER AVA ROBLOX • MZKIX","cek_ava":"CEK AVATAR ROBLOX • MZKIX","settings":"SETTING BOT MZKIX"},"panel_descs":{"welcome":"Selamat datang di MZKIX!","goodbye":"Sampai jumpa lagi!","verifikasi":"Klik untuk verifikasi","role":"Pilih role kamu","pricelist":"Pilih kategori di dropdown bawah!","ticket":"Klik Buka Ticket di bawah, isi formulir nya!","logs":"Log ticket otomatis","sultan":"Leaderboard pelanggan terbaik","reputation":"Bukti transaksi","vouch":"Review buyer","pamer_ava":"Pamer avatar Roblox kamu!","cek_ava":"Cek avatar Roblox siapa aja!","settings":"Setting bot modern"},"pricelist_items":[{"key":"robux","label":"Robux Visend & Vilog","emoji":"💎","items":[{"name":"Visend 50 R$","price":7500},{"name":"Visend 100 R$","price":15000},{"name":"Visend 200 R$","price":30000},{"name":"Visend 300 R$","price":45000},{"name":"Visend 400 R$","price":60000},{"name":"Visend 500 R$","price":75000},{"name":"Visend 750 R$","price":112500},{"name":"Visend 1000 R$","price":150000},{"name":"Visend 2000 R$","price":300000},{"name":"Visend 3000 R$","price":450000},{"name":"Visend 5000 R$","price":750000},{"name":"Visend 10000 R$","price":1500000},{"name":"Vilog 500 R$","price":65000},{"name":"Vilog 750 R$","price":97500},{"name":"Vilog 1000 R$","price":130000},{"name":"Vilog 2000 R$","price":260000},{"name":"Vilog 3000 R$","price":390000},{"name":"Vilog 5000 R$","price":650000},{"name":"Vilog 10000 R$","price":1300000}]},{"key":"plus","label":"Roblox Plus","emoji":"👑","items":[{"name":"1 Bulan","price":25000},{"name":"3 Bulan","price":65000}]},{"key":"akun","label":"Akun Roblox","emoji":"👾","items":[{"name":"Akun Polosan","price":10000}]},{"key":"bot","label":"Jasa Buat Bot","emoji":"🤖","items":[{"name":"Bot Simple","price":30000},{"name":"Bot Full Fitur","price":100000}]},{"key":"server","label":"Jasa Server DC","emoji":"🖥️","items":[{"name":"Setup Basic","price":25000},{"name":"Setup Full","price":75000},{"name":"Perbaiki Server","price":20000}]},{"key":"coding","label":"Jasa Coding","emoji":"💻","items":[{"name":"Fix Error Kecil","price":15000}]},{"key":"desain","label":"Jasa Desain","emoji":"🎨","items":[{"name":"Logo Simple","price":15000},{"name":"Banner Server","price":25000},{"name":"Paket Branding","price":50000}]},{"key":"hosting","label":"Hosting Bot","emoji":"☁️","items":[{"name":"1 Bulan","price":30000},{"name":"3 Bulan","price":80000}]},{"key":"rekber","label":"Rekber / Rekbar","emoji":"📦","items":[{"name":"Fee Rekber","price":5000}]}]}
def load_settings():
    try:
        with open(SETTINGS_FILE) as f: d=json.load(f); m=DEFAULT_SETTINGS.copy(); m.update(d); return m
    except: return DEFAULT_SETTINGS.copy()
def save_settings():
    with open(SETTINGS_FILE,"w") as f: json.dump(BOT_SETTINGS,f,indent=2)
BOT_SETTINGS=load_settings()
def load_data():
    try:
        with open(DATA_FILE) as f: return json.load(f)
    except: return {"testi":86,"vouch":49,"sultan":{}}
def save_data():
    with open(DATA_FILE,"w") as f: json.dump({"testi":testi_counter,"vouch":vouch_counter,"sultan":sultan_data,"sultan_msg_id":BOT_SETTINGS.get("sultan_msg_id",0)},f)
_data=load_data(); testi_counter=_data.get("testi",86); vouch_counter=_data.get("vouch",49); sultan_data=_data.get("sultan",{}); BOT_SETTINGS["sultan_msg_id"]=_data.get("sultan_msg_id",BOT_SETTINGS.get("sultan_msg_id",0))
def norm_sultan():
    global sultan_data; n={}
    for k,v in sultan_data.items(): n[int(k)]=v if isinstance(v,dict) else {"total":int(v),"count":1}
    sultan_data=n
norm_sultan()
ticket_data={}
intents=discord.Intents.all()
bot=commands.Bot(command_prefix=lambda b,m: BOT_SETTINGS.get("bot_prefix","!"),intents=intents)
def get_ch(k): return bot.get_channel(BOT_SETTINGS.get(k,0))
def get_color(k="bot_color"):
    try: return int(BOT_SETTINGS.get(k,"0x2B1A4D"),16)
    except: return 0x2B1A4D
def get_banner(k="banner_main"): return BOT_SETTINGS.get(k,BANNER_MAIN)
def fmt_rp(n):
    try: return f"{int(n):,}".replace(",",".")
    except: return str(n)
def on_off(v): return "🟢 ON" if v else "🔴 OFF"
def build_robux_items():
    vr=BOT_SETTINGS.get("visend_rate",150); vl=BOT_SETTINGS.get("vilog_rate",130); items=[]
    for n in [50,100,200,300,400,500,750,1000,2000,3000,5000,10000]: items.append({"name":f"Visend {n} R$","price":int(n*vr)})
    for n in [500,750,1000,2000,3000,5000,10000]: items.append({"name":f"Vilog {n} R$","price":int(n*vl)})
    return items
def refresh_robux_prices():
    cat=next((c for c in BOT_SETTINGS.get("pricelist_items",[]) if c["key"]=="robux"),None)
    if cat: cat["items"]=build_robux_items(); save_settings()
def mzkix_embed(t,d,c=None,color=None):
    col=color if color is not None else (c if c is not None else get_color("bot_color")); e=discord.Embed(title=t,description=d,color=col); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX")); return e
@bot.event
async def on_ready():
    print(f"✅ {bot.user}"); await bot.change_presence(activity=discord.Game(name=BOT_SETTINGS.get("bot_status","MZKIX")))
    try: await bot.tree.sync()
    except Exception as e: print(e)
    if not auto_update_sultan.is_running(): auto_update_sultan.start()
async def card(member,is_welcome):
    try: bg=Image.open(BOT_SETTINGS.get("welcome_file" if is_welcome else "goodbye_file",WELCOME_FILE)).convert("RGBA").resize((1000,400))
    except: bg=Image.new("RGBA",(1000,400),(43,26,77,255))
    bg=Image.alpha_composite(bg,Image.new("RGBA",(1000,400),(0,0,0,80)))
    async with aiohttp.ClientSession() as s:
        async with s.get(str(member.display_avatar.url)) as r: data=await r.read()
    av=Image.open(io.BytesIO(data)).convert("RGBA").resize((220,220)); mask=Image.new("L",(220,220),0); ImageDraw.Draw(mask).ellipse((0,0,220,220),fill=255); ImageDraw.Draw(bg).ellipse((390,30,610,250),fill=(255,255,255,255)); bg.paste(av,(390,30),mask); d=ImageDraw.Draw(bg)
    try: f1=ImageFont.truetype("arialbd.ttf",70); f2=ImageFont.truetype("arialbd.ttf",45)
    except: f1=ImageFont.load_default(); f2=ImageFont.load_default()
    def ct(t,y,f,fill):
        w=d.textbbox((0,0),t,font=f)[2]; d.text(((1000-w)/2,y),t,font=f,fill=fill)
    try: r,g,b=[int(x) for x in BOT_SETTINGS.get("welcome_card_color","255,45,45").split(",")]
    except: r,g,b=255,45,45
    ct(BOT_SETTINGS.get("welcome_card_text" if is_welcome else "goodbye_card_text","WELCOME"),260,f1,(r,g,b,255)); ct(member.name.upper(),330,f2,(255,255,255,255)); buf=io.BytesIO(); bg.convert("RGB").save(buf,format="PNG"); buf.seek(0); return discord.File(buf,filename="welcome_mzkix.png" if is_welcome else "goodbye_mzkix.png")
@bot.event
async def on_member_join(m):
    if BOT_SETTINGS.get("maintenance") or not BOT_SETTINGS.get("welcome_on"): return
    ch=get_ch("ch_welcome")
    if not ch: return
    e=discord.Embed(color=get_color("bot_color_welcome")); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=f"{parse_emoji(BOT_SETTINGS.get('emoji_welcome','👋'))} **{BOT_SETTINGS.get('welcome_title')}**\n\nHalo {m.mention}!\n{BOT_SETTINGS.get('welcome_desc')}\n\n✅ Verifikasi di <#{BOT_SETTINGS.get('ch_verifikasi')}>\n📋 Harga di <#{BOT_SETTINGS.get('ch_pricelist')}>\n🎫 Order di <#{BOT_SETTINGS.get('ch_ticket')}>\n💎 Vouch di <#{BOT_SETTINGS.get('ch_vouch')}>\n⭐ Reputasi di <#{BOT_SETTINGS.get('ch_reputation')}>\n👑 Sultan di <#{BOT_SETTINGS.get('ch_sultan')}>\n✨ Pamer ava di <#{BOT_SETTINGS.get('ch_pamer_ava')}>"; e.set_footer(text=BOT_SETTINGS.get("welcome_footer","MZKIX").replace("{count}",str(m.guild.member_count)))
    try: f=await card(m,True); e.set_image(url="attachment://welcome_mzkix.png"); await ch.send(content=f"{m.mention} Selamat datang! 🎉",embed=e,file=f)
    except: e.set_image(url=get_banner("banner_welcome")); await ch.send(content=f"{m.mention} Selamat datang! 🎉",embed=e)
@bot.event
async def on_member_remove(m):
    if not BOT_SETTINGS.get("goodbye_on"): return
    ch=get_ch("ch_goodbye")
    if not ch: return
    e=discord.Embed(title=f"{parse_emoji(BOT_SETTINGS.get('emoji_goodbye','👋'))} {BOT_SETTINGS.get('goodbye_title')} 😢",description=f"**{m.name}** telah meninggalkan **MZKIX**.\n\n{BOT_SETTINGS.get('goodbye_desc')}",color=0xFF4444); e.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX"))
    try: f=await card(m,False); e.set_image(url="attachment://goodbye_mzkix.png"); await ch.send(embed=e,file=f)
    except: e.set_image(url=get_banner("banner_main")); await ch.send(embed=e)
class VerifView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Verifikasi Sekarang",style=discord.ButtonStyle.success,custom_id="verif_btn")
    async def verif(self,inter,btn):
        btn.emoji=parse_emoji(BOT_SETTINGS.get("emoji_verif_btn","✅"))
        if BOT_SETTINGS.get("maintenance"): await inter.response.send_message(BOT_SETTINGS.get("maintenance_msg"),ephemeral=True); return
        rn=BOT_SETTINGS.get("verif_role_name","Member"); role=discord.utils.get(inter.guild.roles,name=rn)
        if not role: role=await inter.guild.create_role(name=rn,colour=discord.Colour.green())
        if role in inter.user.roles: await inter.response.send_message("Lu udah terverifikasi!",ephemeral=True); return
        await inter.user.add_roles(role); await inter.response.send_message(f"✅ Berhasil verifikasi! {inter.user.mention}!\n🛒 <#{BOT_SETTINGS.get('ch_pricelist')}>\n🎫 <#{BOT_SETTINGS.get('ch_ticket')}>",ephemeral=True)
class RoleView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    async def tog(self,inter,name):
        role=discord.utils.get(inter.guild.roles,name=name)
        if not role: role=await inter.guild.create_role(name=name)
        if role in inter.user.roles: await inter.user.remove_roles(role); await inter.response.send_message(f"❌ Role `{name}` dihapus!",ephemeral=True)
        else: await inter.user.add_roles(role); await inter.response.send_message(f"✅ Role `{name}` ditambahkan!",ephemeral=True)
    @discord.ui.button(label="Buyer Robux",style=discord.ButtonStyle.primary,custom_id="r1",emoji="💎")
    async def b1(self,i,b): await self.tog(i,"Buyer Robux")
    @discord.ui.button(label="Buyer Akun",style=discord.ButtonStyle.primary,custom_id="r2",emoji="👾")
    async def b2(self,i,b): await self.tog(i,"Buyer Akun")
    @discord.ui.button(label="Buyer Jasa",style=discord.ButtonStyle.primary,custom_id="r3",emoji="🛠️")
    async def b3(self,i,b): await self.tog(i,"Buyer Jasa")
    @discord.ui.button(label="Seller",style=discord.ButtonStyle.success,custom_id="r4",emoji="💎")
    async def b4(self,i,b): await self.tog(i,"Seller")
    @discord.ui.button(label="Notif Promo",style=discord.ButtonStyle.secondary,custom_id="r5",emoji="📢")
    async def b5(self,i,b): await self.tog(i,"Notif Promo")
    @discord.ui.button(label="Giveaway",style=discord.ButtonStyle.secondary,custom_id="r6",emoji="🎁")
    async def b6(self,i,b): await self.tog(i,"Giveaway")
def pricelist_home_embed(inter):
    s=BOT_SETTINGS; e=discord.Embed(title=f"{parse_emoji(s.get('emoji_pricelist','🛒'))} PRICELIST MZKIX • SUPER LENGKAP 🌟",description="**12 Jualan Terbaik • Harga Termurah • Kualitas Sultan!**\n\nPilih kategori di **dropdown bawah** buat liat harga nya!\n\n⭐ Udah 100+ Testi & Vouch! Aman 100%!",color=get_color("bot_color_pricelist")); e.set_author(name=s.get("bot_name","MZKIX"),icon_url=inter.guild.me.display_avatar.url if inter.guild.me else None); e.set_image(url=s.get("banner_pricelist",BANNER_PRICELIST)); e.set_footer(text="MZKIX • Pilih Kategori di Bawah • Aman • Cepat • Terpercaya"); return e
def pricelist_kat_embed(inter,key):
    s=BOT_SETTINGS; cat=next((c for c in s.get("pricelist_items",[]) if c["key"]==key),None)
    if not cat: return pricelist_home_embed(inter)
    lines=""
    for it in cat.get("items",[]): lines+=f"`{it['name']} - Rp {fmt_rp(it['price'])}`\n"
    if not lines: lines="Belum ada harga, chat admin!"
    e=discord.Embed(title=f"{parse_emoji(cat.get('emoji','💎'))} {cat.get('label','')} ",description=f"{lines}\n────────────────────────\n\nPilih kategori lain di dropdown bawah! 👇",color=get_color("bot_color_pricelist")); e.set_author(name=s.get("bot_name","MZKIX"),icon_url=inter.guild.me.display_avatar.url if inter.guild.me else None); e.set_image(url=s.get("banner_pricelist",BANNER_PRICELIST)); e.set_footer(text="MZKIX • Aman • Cepat • Terpercaya"); return e
class PricelistSelect(discord.ui.Select):
    def __init__(self):
        opts=[discord.SelectOption(label="Home Pricelist",value="home",emoji=parse_emoji(BOT_SETTINGS.get("emoji_pricelist","🏠"),"🏠"))]
        for c in BOT_SETTINGS.get("pricelist_items",[]): opts.append(discord.SelectOption(label=c.get("label","")[:100],value=c["key"],emoji=parse_emoji(c.get("emoji","💎"))))
        opts.append(discord.SelectOption(label="Pembayaran & Cara Order",value="bayar",emoji="💳")); super().__init__(placeholder="🛒 Pilih Kategori Harga...",options=opts,min_values=1,max_values=1,custom_id="pricelist_select")
    async def callback(self,inter):
        if self.values[0]=="home": await inter.response.edit_message(embed=pricelist_home_embed(inter),view=PricelistView())
        elif self.values[0]=="bayar":
            e=discord.Embed(title="💳 PEMBAYARAN & CARA ORDER",description=f"**Scan QRIS Di Bawah!**\n\nAtas Nama: MZKIX\nMetode: QRIS / DANA / OVO / GOPAY / BANK\n\n1️⃣ Buka Ticket di <#{BOT_SETTINGS.get('ch_ticket')}>\n2️⃣ Isi Formulir\n3️⃣ Bayar via QRIS\n4️⃣ Kirim Bukti -> Admin Proses!",color=0xFF4444); e.set_image(url=BOT_SETTINGS.get("qris",QRIS_MZKIX)); await inter.response.edit_message(embed=e,view=PricelistView())
        else: await inter.response.edit_message(embed=pricelist_kat_embed(inter,self.values[0]),view=PricelistView())
class PricelistView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None); self.add_item(PricelistSelect()); b1=discord.ui.Button(label="Buka Ticket",style=discord.ButtonStyle.success,emoji=parse_emoji(BOT_SETTINGS.get("emoji_buka_ticket","🎫"))); b1.callback=self.go_ticket; self.add_item(b1); b2=discord.ui.Button(label="Lihat Testi",style=discord.ButtonStyle.secondary,emoji="⭐"); b2.callback=self.go_testi; self.add_item(b2)
    async def go_ticket(self,inter): await inter.response.send_message(f"Siap order? Buka ticket di <#{BOT_SETTINGS.get('ch_ticket')}> ya! 🎫",ephemeral=True)
    async def go_testi(self,inter): await inter.response.send_message(f"Cek testi di <#{BOT_SETTINGS.get('ch_reputation')}> & vouch di <#{BOT_SETTINGS.get('ch_vouch')}> ⭐",ephemeral=True)
@bot.tree.command(name="setup-pricelist",description="Kirim Pricelist Modern (Admin)")
async def setup_pricelist(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    ch=get_ch("ch_pricelist"); await ch.send(embed=pricelist_home_embed(inter),view=PricelistView()); await inter.response.send_message(f"✅ Pricelist dikirim ke {ch.mention}!",ephemeral=True)
@bot.tree.command(name="kirim-pricelist",description="Kirim Pricelist Modern (Admin)")
async def kirim_pricelist(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    ch=get_ch("ch_pricelist"); await ch.send(embed=pricelist_home_embed(inter),view=PricelistView()); await inter.response.send_message(f"✅ Pricelist dikirim ke {ch.mention}!",ephemeral=True)
class UlasanModal(discord.ui.Modal,title="Kasih Ulasan"):
    def __init__(self,rating,info): super().__init__(); self.rating=rating; self.info=info; self.ulasan=discord.ui.TextInput(label="Ulasan Lu (Opsional)",placeholder="Fast respon, aman banget!",required=False,style=discord.TextStyle.paragraph,max_length=500); self.add_item(self.ulasan)
    async def on_submit(self,inter):
        global vouch_counter; vouch_counter+=1; save_data(); stars="⭐"*self.rating; e=discord.Embed(color=get_color("bot_color_vouch")); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=f"🧾 **Vouch #{vouch_counter}**\n────────────────────────\n\n👤 **Pelanggan:** {inter.user.mention} ( {inter.user.name} )\n➕ **Layanan Produk:** `{self.info.get('produk','-')}`\n⭐ **Ratting:** {stars} ( {self.rating} / 5 )\n✨ **Ulasan:** {self.ulasan.value or '-'}\n🛡️ **Seller / Staff:** `{self.info.get('seller','MZKIX')}`\n🎫 **ID Tiket:** `{self.info.get('tiket_id','-')}`\n\n────────────────────────"; e.set_image(url=get_banner("banner_main")); e.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX")); t=get_ch("ch_vouch"); msg=await t.send(embed=e)
        if BOT_SETTINGS.get("vouch_react"): await msg.add_reaction("⭐"); await msg.add_reaction("❤️")
        await inter.response.send_message(f"✅ Makasih vouch nya! ⭐{self.rating}/5\nVouch lu udah ke-post di {t.mention}!",ephemeral=True)
class RatingView(discord.ui.View):
    def __init__(self,info): super().__init__(timeout=None); self.info=info
    async def pick(self,inter,r): await inter.response.send_modal(UlasanModal(r,self.info))
    @discord.ui.button(label="1",style=discord.ButtonStyle.secondary,emoji="⭐")
    async def r1(self,i,b): await self.pick(i,1)
    @discord.ui.button(label="2",style=discord.ButtonStyle.secondary,emoji="⭐")
    async def r2(self,i,b): await self.pick(i,2)
    @discord.ui.button(label="3",style=discord.ButtonStyle.secondary,emoji="⭐")
    async def r3(self,i,b): await self.pick(i,3)
    @discord.ui.button(label="4",style=discord.ButtonStyle.secondary,emoji="⭐")
    async def r4(self,i,b): await self.pick(i,4)
    @discord.ui.button(label="5",style=discord.ButtonStyle.success,emoji="⭐")
    async def r5(self,i,b): await self.pick(i,5)
    @discord.ui.button(label="Skip",style=discord.ButtonStyle.danger,emoji="❌")
    async def sk(self,i,b): await i.response.send_message("Oke, makasih udah order di MZKIX! 💎",ephemeral=True)
class TicketModal(discord.ui.Modal,title="Formulir Pemesanan Tiket"):
    jenis=discord.ui.TextInput(label="Jenis Produk",placeholder="Contoh: robux payout 14 day",required=True,max_length=100); jumlah=discord.ui.TextInput(label="Jumlah Produk",placeholder="9999",required=True,max_length=10,default="1"); catatan=discord.ui.TextInput(label="Catatan Tambahan",placeholder="Tuliskan catatan tambahan jika ada...",required=False,style=discord.TextStyle.paragraph,max_length=1000)
    async def on_submit(self,inter):
        await inter.response.defer(ephemeral=True)
        if BOT_SETTINGS.get("maintenance"): await inter.followup.send(BOT_SETTINGS.get("maintenance_msg"),ephemeral=True); return
        if not BOT_SETTINGS.get("ticket_on"): await inter.followup.send("❌ Ticket lagi dimatiin!",ephemeral=True); return
        g=inter.guild; ov={g.default_role:discord.PermissionOverwrite(view_channel=False),inter.user:discord.PermissionOverwrite(view_channel=True,send_messages=True,read_message_history=True),g.me:discord.PermissionOverwrite(view_channel=True,send_messages=True,manage_channels=True)}
        for r in g.roles:
            if r.permissions.administrator: ov[r]=discord.PermissionOverwrite(view_channel=True,send_messages=True)
        cat_id=BOT_SETTINGS.get("ticket_category_id",1576392763132485805); cat=g.get_channel(cat_id)
        if not cat or not isinstance(cat,discord.CategoryChannel):
            cat=discord.utils.get(g.categories,name="TICKET")
            if not cat: cat=await g.create_category("TICKET")
        ch=await g.create_text_channel(f"ticket-{inter.user.name}",category=cat,overwrites=ov); tid=f"MZKIX-{random.randint(100,999)}"; info={"user_id":inter.user.id,"produk":self.jenis.value,"jumlah":self.jumlah.value,"nominal":0,"catatan":self.catatan.value or "-","tiket_id":f"#{tid}","seller":g.me.display_name,"claimed_by":None,"created_at":datetime.now()}; ticket_data[ch.id]=info; e=discord.Embed(color=get_color("bot_color_ticket")); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=f"🔔 {inter.user.mention} membuka tiket!\n@Owner\n\n🎫 **Tiket #{tid}**\n\nHalo {inter.user.mention}, staff kami akan segera melayani pesanan Anda.\n\n✨ **Jenis Produk:** `{self.jenis.value}`\n✨ **Jumlah Produk:** `{self.jumlah.value}`\n**Catatan Tambahan:**\n{self.catatan.value or '-'}\n\n────────────────────────\n\n💳 **Bayar via QR di bawah ini ya!**"; e.set_image(url=BOT_SETTINGS.get("qris",QRIS_MZKIX)); e.set_footer(text=f"{datetime.now().strftime('%m/%d/%y, %I:%M %p')} • Tiket ID: {tid} | Pembuat: {inter.user.name}"); await ch.send(embed=e,view=TicketActionView(info)); await inter.followup.send(f"✅ Ticket dibuat! {ch.mention}",ephemeral=True)
class NominalModal(discord.ui.Modal,title="Isi Nominal Transaksi"):
    def __init__(self,view_ref,auto_close=False): super().__init__(); self.view_ref=view_ref; self.auto_close=auto_close; self.nominal=discord.ui.TextInput(label="Nominal / Total (Angka aja)",placeholder="Contoh: 2340000",required=True,max_length=15); self.add_item(self.nominal)
    async def on_submit(self,inter):
        try: nom=int(self.nominal.value.replace(".","").replace(",","").replace("Rp","").strip())
        except: await inter.response.send_message("❌ Harus angka! Contoh: 2340000",ephemeral=True); return
        self.view_ref.info["nominal"]=nom; ticket_data[inter.channel.id]=self.view_ref.info
        if self.auto_close:
            await inter.response.send_message(f"✅ Nominal Rp {fmt_rp(nom)} di-set!",ephemeral=True); await inter.channel.send(f"📸 **{inter.user.mention}, kirim FOTO TESTIMONI nya di sini!**\n\nKirim 1 foto aja (bukti transfer / screenshot) dalam **60 detik**.\nKalo ga ada foto, ketik `skip`.\n\nFoto ini bakal muncul di Testi #reputation!")
            def check(m): return m.author==inter.user and m.channel==inter.channel and (m.attachments or m.content.lower().strip()=="skip")
            foto_url=None
            try:
                msg=await inter.client.wait_for("message",check=check,timeout=60)
                if msg.attachments: foto_url=msg.attachments[0].url
            except: foto_url=None
            await self.view_ref.do_close(inter,foto_url=foto_url)
        else: await inter.response.send_message(f"✅ Nominal di-set jadi Rp {fmt_rp(nom)}!\n\nSekarang pencet **Done** buat selesaikan + isi Link Foto!",ephemeral=True); await inter.channel.send(f"🪙 **Nominal di-set oleh {inter.user.mention}: Rp {fmt_rp(nom)}**")
class DoneModal(discord.ui.Modal,title="Selesaikan Pesanan - Done"):
    def __init__(self,view_ref): super().__init__(); self.view_ref=view_ref; self.nominal=discord.ui.TextInput(label="Total Belanja (Angka aja)",placeholder="Contoh: 2340000",required=True,max_length=15); self.foto=discord.ui.TextInput(label="Link Foto Testimoni (Opsional)",placeholder="Tempel link foto di sini, kosongin kalo ga ada",required=False,style=discord.TextStyle.paragraph,max_length=500); self.add_item(self.nominal); self.add_item(self.foto)
    async def on_submit(self,inter):
        try: nom=int(self.nominal.value.replace(".","").replace(",","").replace("Rp","").strip())
        except: await inter.response.send_message("❌ Total Belanja harus angka! Contoh: 2340000",ephemeral=True); return
        self.view_ref.info["nominal"]=nom; ticket_data[inter.channel.id]=self.view_ref.info
        foto_url=self.foto.value.strip() or None
        if foto_url and not foto_url.startswith("http"): foto_url=None
        await inter.response.send_message(f"✅ Total Belanja: Rp {fmt_rp(nom)}\n📸 Foto: {'Ada ✅' if foto_url else 'Ga ada - skip'}\n\n⏳ Lagi proses tutup ticket...",ephemeral=True)
        await self.view_ref.do_close(inter,foto_url=foto_url)
class TicketActionView(discord.ui.View):
    def __init__(self,info): super().__init__(timeout=None); self.info=info
    async def do_close(self,inter,foto_url=None):
        info=self.info; pembeli=inter.guild.get_member(info.get("user_id",inter.user.id)) or inter.user; ditutup=inter.user; created=info.get("created_at",datetime.now()); closed=datetime.now(); dur=closed-created; menit=int(dur.total_seconds()//60); dur_str=f"{int(dur.total_seconds())} Detik" if menit<1 else f"{menit} Menit"; log=get_ch("ch_logs")
        if log:
            le=discord.Embed(color=0xFFD700); le.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); le.description=f"🎫 **LOG TIKET • {info.get('tiket_id','-')}**\n────────────────────────\n\n🔷 **Informasi Tiket**\n\n**Pelanggan**\n{pembeli.mention}\n\n**Ditutup Oleh**\n{ditutup.mention}\n\n**Waktu Dibuat**\n{created.strftime('%B %d, %Y at %I:%M %p')}\n\n**Waktu Ditutup**\n{closed.strftime('%B %d, %Y at %I:%M %p')}\n\n**Durasi Layanan**\n`{dur_str}`\n\n────────────────────────\n\n✚ **Detail Pesanan**\n\n**Produk**\n`{info.get('produk','-')}`\n\n**Jumlah**\n`{info.get('jumlah','-')}`\n\n**Total Transaksi**\n`Rp {fmt_rp(info.get('nominal',0))}`\n\n────────────────────────"; le.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX")); await log.send(embed=le)
        if pembeli.id not in sultan_data: sultan_data[pembeli.id]={"total":0,"count":0}
        if isinstance(sultan_data[pembeli.id],int): sultan_data[pembeli.id]={"total":sultan_data[pembeli.id],"count":1}
        sultan_data[pembeli.id]["total"]+=info.get("nominal",0); sultan_data[pembeli.id]["count"]+=1; save_data()
        try: await update_sultan_board(inter.guild)
        except: pass
        global testi_counter; testi_counter+=1; save_data(); te=discord.Embed(color=get_color("bot_color")); te.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); te.description=f"⭐ **{BOT_SETTINGS.get('testi_title')}**\n────────────────────────\n\n🎫 **No Testi:** `#{testi_counter}`\n👤 **Pembeli:** {pembeli.mention} ( {pembeli.name} )\n➕ **Produk:** `{info.get('produk','-')}`\n🪙 **Nominal:** `{fmt_rp(info.get('nominal',0))}`\n📅 **Tanggal:** `{datetime.now().strftime('%m/%d/%y')}`\n✅ **Status:** `Done`\n\n────────────────────────\n\n⭐ *Terima kasih sudah membeli dan mempercayai toko kami!*\n\n────────────────────────"; te.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX"))
        if foto_url: te.set_image(url=foto_url)
        rep=get_ch("ch_reputation"); await rep.send(embed=te)
        if foto_url: await inter.channel.send(f"📸 Foto testimoni udah ke-save! Cek di {rep.mention}!")
        try:
            dm=discord.Embed(title="⭐ PESANAN SELESAI - KASIH VOUCH YUK!",description=f"Halo {pembeli.mention}!\n\nPesanan lu udah selesai! 💎\n\n🛒 **Produk:** `{info.get('produk','-')}`\n🎫 **ID:** `{info.get('tiket_id','-')}`\n\nKasih rating 1-5 di bawah ya!",color=0xFFD700); await pembeli.send(embed=dm,view=RatingView(info))
        except: pass
        try: await inter.followup.send(f"Ticket akan ditutup dalam {BOT_SETTINGS.get('auto_delete_ticket',5)} detik...\n📩 DM vouch udah dikirim!\n📋 Log + Sultan + Testi udah ke-update di {rep.mention}!",ephemeral=True)
        except: pass
        await discord.utils.sleep_until(datetime.now()+timedelta(seconds=BOT_SETTINGS.get("auto_delete_ticket",5)))
        try: await inter.channel.delete()
        except: pass
        if inter.channel.id in ticket_data: del ticket_data[inter.channel.id]
    @discord.ui.button(label="Tutup Tiket",style=discord.ButtonStyle.danger)
    async def tutup(self,inter,btn):
        btn.emoji=parse_emoji(BOT_SETTINGS.get("emoji_tutup","🔒"))
        if not is_staff(inter.user): await inter.response.send_message("❌ Cuma Staff yang bisa pencet tombol ini!",ephemeral=True); return
        if self.info.get("nominal",0)==0: await inter.response.send_modal(NominalModal(self,auto_close=True)); return
        await inter.response.defer(ephemeral=True); await self.do_close(inter)
    @discord.ui.button(label="Klaim Tiket",style=discord.ButtonStyle.primary)
    async def klaim(self,inter,btn):
        btn.emoji=parse_emoji(BOT_SETTINGS.get("emoji_klaim","🛡️"))
        if not is_staff(inter.user): await inter.response.send_message("❌ Cuma Staff yang bisa klaim!",ephemeral=True); return
        if self.info.get("claimed_by"): await inter.response.send_message("❌ Udah diklaim!",ephemeral=True); return
        self.info["claimed_by"]=inter.user.id; self.info["seller"]=inter.user.display_name; btn.disabled=True; btn.label=f"Diklaim oleh {inter.user.display_name}"; await inter.response.edit_message(view=self); await inter.followup.send(f"🛡️ Ticket diklaim oleh {inter.user.mention}!",ephemeral=False)
    @discord.ui.button(label="Done",style=discord.ButtonStyle.success)
    async def done(self,inter,btn):
        btn.emoji=parse_emoji(BOT_SETTINGS.get("emoji_done","✅"))
        if not is_staff(inter.user): await inter.response.send_message("❌ Cuma Staff yang bisa pencet Done!",ephemeral=True); return
        await inter.response.send_modal(DoneModal(self))
class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Buka Ticket",style=discord.ButtonStyle.primary,custom_id="open_ticket")
    async def open_ticket(self,inter,btn):
        btn.emoji=parse_emoji(BOT_SETTINGS.get("emoji_buka_ticket","🎫"))
        if BOT_SETTINGS.get("maintenance"): await inter.response.send_message(BOT_SETTINGS.get("maintenance_msg"),ephemeral=True); return
        if not BOT_SETTINGS.get("ticket_on"): await inter.response.send_message("❌ Ticket lagi dimatiin!",ephemeral=True); return
        await inter.response.send_modal(TicketModal())
@bot.tree.command(name="setup-ticket",description="Kirim Ticket Simpel (Admin)")
async def setup_ticket(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    ch=get_ch("ch_ticket"); e=discord.Embed(title=f"{parse_emoji(BOT_SETTINGS.get('emoji_ticket','🎫'))} {BOT_SETTINGS.get('ticket_title')}",description="Mau Order? Gampang Banget!\n\nKlik **Buka Ticket** di bawah, isi formulir nya, admin langsung proses!\n\n⚡ Fast Respon | 🛡️ Aman 100% | 💎 Garansi Full",color=get_color("bot_color_ticket")); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.set_image(url=get_banner("banner_ticket")); e.set_footer(text="MZKIX • Jangan DM Admin Langsung, Buka Ticket!"); await ch.send(embed=e,view=TicketView()); await inter.response.send_message(f"✅ Ticket dikirim ke {ch.mention}!",ephemeral=True)
@bot.tree.command(name="setup-verifikasi",description="Kirim panel verifikasi")
async def setup_verif(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    ch=get_ch("ch_verifikasi"); e=discord.Embed(title=f"{parse_emoji(BOT_SETTINGS.get('emoji_verif','✅'))} {BOT_SETTINGS.get('verif_title')} 🌟",description=f"**Selamat Datang di MZKIX!**\n\n{BOT_SETTINGS.get('verif_desc')}\n\nKlik tombol **Verifikasi Sekarang** di bawah!",color=0x00FF88); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.set_image(url=get_banner("banner_main")); await ch.send(embed=e,view=VerifView()); await inter.response.send_message(f"✅ Verifikasi dikirim ke {ch.mention}!",ephemeral=True)
@bot.tree.command(name="setup-role",description="Kirim panel ambil role")
async def setup_role(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    ch=get_ch("ch_role"); e=discord.Embed(title=f"{parse_emoji(BOT_SETTINGS.get('emoji_role','🎭'))} {BOT_SETTINGS.get('role_title')} ✨",description=f"**{BOT_SETTINGS.get('role_desc')}**\n\n💎 **Buyer Robux**\n👾 **Buyer Akun**\n🛠️ **Buyer Jasa**\n💎 **Seller**\n📢 **Notif Promo**\n🎁 **Giveaway**",color=0x9B59B6); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.set_image(url=get_banner("banner_main")); await ch.send(embed=e,view=RoleView()); await inter.response.send_message(f"✅ Role dikirim ke {ch.mention}!",ephemeral=True)
def build_sultan_embed(g):
    ss=sorted(sultan_data.items(),key=lambda x: x[1].get("total",0) if isinstance(x[1],dict) else int(x[1]),reverse=True)[:10]; tp=len(sultan_data); tpes=sum(v.get("count",0) if isinstance(v,dict) else 1 for v in sultan_data.values()); tom=sum(v.get("total",0) if isinstance(v,dict) else int(v) for v in sultan_data.values()); d=f"🏆 **TOP 10 SULTAN {BOT_SETTINGS.get('bot_name','MZKIX').split('•')[0].strip()}**\n\n**{BOT_SETTINGS.get('bot_name','MZKIX')} • LEADERBOARD PELANGGAN TERBAIK**\nDaftar peringkat pelanggan setia dengan akumulasi nominal pembelian tertinggi.\n\n"; medals=["🥇","🥈","🥉"]
    for i,(uid,data) in enumerate(ss):
        tot=data.get("total",0) if isinstance(data,dict) else int(data); cnt=data.get("count",0) if isinstance(data,dict) else 1; mem=g.get_member(uid) if g else None; nm=f"{mem.mention} ( {mem.name} )" if mem else f"<@{uid}> ( - )"; med=medals[i] if i<3 else "🏅"; d+=f"{med} **Peringkat #{i+1}** - {nm}\n└ Rp {fmt_rp(tot)} • {cnt}x Transaksi\n\n"
    if not ss: d+="Belum ada sultan! 💎\n\n"
    d+=f"📊 **STATISTIK TRANSAKSI**\n• Pembeli: {tp} Pembeli\n• Pesanan: {tpes} Pesanan\n• Omset: Rp {fmt_rp(tom)}\n\n⚡ *Auto update tiap 1 menit & tiap ada transaksi baru.*\nTerakhir diperbarui: {datetime.now().strftime('%Y-%m-%d %H:%M')} WIB"; e=discord.Embed(color=0xFFD700); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=d; e.set_image(url=get_banner("banner_main")); e.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX")); return e
async def update_sultan_board(g=None):
    if g is None:
        if not bot.guilds: return
        g=bot.guilds[0]
    ch=get_ch("ch_sultan")
    if not ch: return
    e=build_sultan_embed(g); mid=BOT_SETTINGS.get("sultan_msg_id",0)
    try:
        if mid: msg=await ch.fetch_message(mid); await msg.edit(embed=e); return
    except: pass
    msg=await ch.send(embed=e); BOT_SETTINGS["sultan_msg_id"]=msg.id; save_settings()
@tasks.loop(minutes=1)
async def auto_update_sultan():
    if not bot.is_ready(): return
    try: await update_sultan_board()
    except Exception as e: print(e)
@bot.tree.command(name="setup-top-sultan",description="Kirim Papan Top Sultan Otomatis (Admin)")
async def setup_top_sultan(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    await inter.response.send_message("⏳ Mengirim papan Top Sultan...",ephemeral=True); await update_sultan_board(inter.guild); await inter.followup.send(f"✅ Papan Top Sultan udah dikirim ke {get_ch('ch_sultan').mention}!",ephemeral=True)
@bot.tree.command(name="top-sultan",description="Refresh Top Sultan")
async def top_sultan(inter): await inter.response.send_message("⏳ Refresh...",ephemeral=True); await update_sultan_board(inter.guild); await inter.followup.send(f"✅ Udah di-refresh di {get_ch('ch_sultan').mention}!",ephemeral=True)
@bot.tree.command(name="sultan-add",description="Tambah Sultan Manual (Admin)")
async def sultan_add(inter,pembeli:discord.Member,nominal:int,produk:str="-"):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    if pembeli.id not in sultan_data: sultan_data[pembeli.id]={"total":0,"count":0}
    if isinstance(sultan_data[pembeli.id],int): sultan_data[pembeli.id]={"total":sultan_data[pembeli.id],"count":1}
    sultan_data[pembeli.id]["total"]+=nominal; sultan_data[pembeli.id]["count"]+=1; save_data(); await update_sultan_board(inter.guild); await inter.response.send_message(f"✅ {pembeli.mention} ditambahin Rp {fmt_rp(nominal)}! Total Rp {fmt_rp(sultan_data[pembeli.id]['total'])} • {sultan_data[pembeli.id]['count']}x Transaksi",ephemeral=True)
@bot.tree.command(name="testi",description="Buat Testi Otomatis - Nominal + Foto (Admin)")
async def testi(inter,pembeli:discord.Member,produk:str,nominal:int,foto:discord.Attachment=None):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    global testi_counter; testi_counter+=1; tanggal=datetime.now().strftime("%m/%d/%y")
    if pembeli.id not in sultan_data: sultan_data[pembeli.id]={"total":0,"count":0}
    if isinstance(sultan_data[pembeli.id],int): sultan_data[pembeli.id]={"total":sultan_data[pembeli.id],"count":1}
    sultan_data[pembeli.id]["total"]+=nominal; sultan_data[pembeli.id]["count"]+=1; save_data()
    try: await update_sultan_board(inter.guild)
    except: pass
    e=discord.Embed(color=get_color("bot_color")); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=f"⭐ **{BOT_SETTINGS.get('testi_title')}**\n────────────────────────\n\n🎫 **No Testi:** `#{testi_counter}`\n👤 **Pembeli:** {pembeli.mention} ( {pembeli.name} )\n➕ **Produk:** `{produk}`\n🪙 **Nominal:** `{fmt_rp(nominal)}`\n📅 **Tanggal:** `{tanggal}`\n✅ **Status:** `Done`\n\n────────────────────────\n\n⭐ *Terima kasih sudah membeli dan mempercayai toko kami!*\n\n────────────────────────"; e.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX"))
    if foto: e.set_image(url=foto.url)
    t=get_ch("ch_reputation"); await t.send(embed=e); await inter.response.send_message(f"✅ Testi #{testi_counter} buat {pembeli.mention} udah dikirim ke {t.mention}!",ephemeral=True)
@bot.tree.command(name="vouch",description="Buat Vouch (Admin)")
async def vouch(inter,pelanggan:discord.Member,produk:str,rating:int,ulasan:str="-",seller:discord.Member=None,id_tiket:str=""):
    if rating<1 or rating>5: await inter.response.send_message("Rating harus 1-5!",ephemeral=True); return
    global vouch_counter; vouch_counter+=1; save_data(); stars="⭐"*rating; sn=seller.display_name if seller else inter.user.display_name; ts=id_tiket if id_tiket else f"#MZKIX-{random.randint(100,999)}"; e=discord.Embed(color=get_color("bot_color_vouch")); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=f"🧾 **Vouch #{vouch_counter}**\n────────────────────────\n\n👤 **Pelanggan:** {pelanggan.mention} ( {pelanggan.name} )\n➕ **Layanan Produk:** `{produk}`\n⭐ **Ratting:** {stars} ( {rating} / 5 )\n✨ **Ulasan:** {ulasan}\n🛡️ **Seller / Staff:** `{sn}`\n🎫 **ID Tiket:** `{ts}`\n\n────────────────────────"; e.set_image(url=get_banner("banner_main")); e.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX")); t=get_ch("ch_vouch"); msg=await t.send(embed=e)
    if BOT_SETTINGS.get("vouch_react"): await msg.add_reaction("⭐"); await msg.add_reaction("❤️")
    await inter.response.send_message(f"✅ Vouch #{vouch_counter} buat {pelanggan.mention} udah dikirim!",ephemeral=True)
@bot.tree.command(name="vouch-buyer",description="Kasih Vouch (Buyer)")
async def vouch_buyer(inter):
    class VM(discord.ui.Modal,title="Kasih Vouch MZKIX"):
        produk=discord.ui.TextInput(label="Produk yang dibeli",placeholder="Robux Visend 500 R$",required=True); rating=discord.ui.TextInput(label="Rating 1-5",placeholder="5",required=True,max_length=1); ulasan=discord.ui.TextInput(label="Ulasan",placeholder="Fast respon, aman banget!",required=False,style=discord.TextStyle.paragraph); seller=discord.ui.TextInput(label="Nama Seller / Staff",placeholder="noname",required=True); id_tiket=discord.ui.TextInput(label="ID Tiket",placeholder="MZKIX-123",required=True)
        async def on_submit(self,inn):
            global vouch_counter; vouch_counter+=1; save_data()
            try: r=int(self.rating.value); r=5 if r<1 or r>5 else r
            except: r=5
            stars="⭐"*r; e=discord.Embed(color=get_color("bot_color_vouch")); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=f"🧾 **Vouch #{vouch_counter}**\n────────────────────────\n\n👤 **Pelanggan:** {inn.user.mention} ( {inn.user.name} )\n➕ **Layanan Produk:** `{self.produk.value}`\n⭐ **Ratting:** {stars} ( {r} / 5 )\n✨ **Ulasan:** {self.ulasan.value or '-'}\n🛡️ **Seller / Staff:** `{self.seller.value}`\n🎫 **ID Tiket:** `#{self.id_tiket.value}`\n\n────────────────────────"; e.set_image(url=get_banner("banner_main")); e.set_footer(text=BOT_SETTINGS.get("bot_footer","MZKIX")); t=get_ch("ch_vouch"); await t.send(embed=e); await inn.response.send_message(f"✅ Makasih vouch nya! Vouch #{vouch_counter} udah dikirim!",ephemeral=True)
    await inter.response.send_modal(VM())
async def get_roblox_avatar(u):
    u=str(u).strip().replace("@","").replace(" ","").lower()
    if not u: return None
    try:
        async with aiohttp.ClientSession() as s:
            uid=None; disp=u
            async with s.post("https://users.roblox.com/v1/usernames/users",json={"usernames":[u],"excludeBannedUsers":False}) as r:
                d=await r.json()
                if d.get("data"): uid=d["data"][0]["id"]; disp=d["data"][0].get("displayName",u); u=d["data"][0].get("name",u)
            if not uid:
                async with s.get(f"https://users.roblox.com/v1/users/search?keyword={u}&limit=1") as r:
                    d=await r.json()
                    if d.get("data"): uid=d["data"][0]["id"]; disp=d["data"][0].get("displayName",u); u=d["data"][0].get("name",u)
            if not uid: return None
            async with s.get(f"https://thumbnails.roblox.com/v1/users/avatar?userIds={uid}&size=420x420&format=Png&isCircular=false") as r2: d2=await r2.json(); av=d2["data"][0]["imageUrl"]
            async with s.get(f"https://users.roblox.com/v1/users/{uid}") as r3: d3=await r3.json(); desc=(d3.get("description","-") or "-")[:200] or "-"; created=d3.get("created","")[:10] or "-"
        return {"user_id":uid,"display_name":disp,"name":u,"avatar":av,"desc":desc,"created":created}
    except Exception as e: print(f"Roblox API error: {e}"); return None
def cek_ava_embed():
    e=discord.Embed(title=f"{parse_emoji(BOT_SETTINGS.get('emoji_cek_ava','🎮'))} {BOT_SETTINGS.get('cek_ava_title')} 🎮",description=f"**{BOT_SETTINGS.get('cek_ava_desc')}**\n\n**CARA PAKE:**\n1️⃣ Pencet **Cek Avatar Gue** di bawah\n2️⃣ Masukin **Username Roblox** lu (contoh: `1mrafii`)\n3️⃣ Bot langsung ngasih liat avatar lu!\n\n**BISA JUGA:**\n🎮 Pencet **Cek Avatar Temen** buat cek avatar temen lu!\n✨ Pencet **Pamerin Ava Gue** buat pamer avatar lu ke semua orang!\n\n**CONTOH USERNAME:**\n`1mrafii` • `builderman` • `Roblox`\n\n⚠️ Jangan pake `@`, jangan ada spasi!",color=0xFF00FF); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.set_image(url=get_banner("banner_main")); e.set_footer(text="MZKIX • Panel Cek Avatar Selalu Di Bawah • Pencet Tombol Di Bawah!"); return e
def pamer_ava_embed():
    e=discord.Embed(title=f"{parse_emoji(BOT_SETTINGS.get('emoji_pamer_ava','✨'))} {BOT_SETTINGS.get('pamer_title')} 🎮",description=f"**Pamerin Avatar Roblox Terkeren Lu!**\n\n**CARA PAMER:**\n1️⃣ Klik **Pamerin Ava Gue** di bawah\n2️⃣ Masukin **Username Roblox** lu\n3️⃣ Bot otomatis ngambil avatar lu\n\n**RULES:**\n{BOT_SETTINGS.get('pamer_rules')}",color=0xFF00FF); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.set_image(url=get_banner("banner_main")); e.set_footer(text="MZKIX • Panel Pamer Ava Selalu Di Bawah!"); return e
async def refresh_cek_ava_panel(guild):
    ch=get_ch("ch_cek_ava")
    if not ch: return
    mid=BOT_SETTINGS.get("cek_ava_msg_id",0)
    if mid:
        try: old=await ch.fetch_message(mid); await old.delete()
        except: pass
    msg=await ch.send(embed=cek_ava_embed(),view=CekAvaPanelView()); BOT_SETTINGS["cek_ava_msg_id"]=msg.id; save_settings()
async def refresh_pamer_panel(guild):
    ch=get_ch("ch_pamer_ava")
    if not ch: return
    mid=BOT_SETTINGS.get("pamer_ava_msg_id",0)
    if mid:
        try: old=await ch.fetch_message(mid); await old.delete()
        except: pass
    msg=await ch.send(embed=pamer_ava_embed(),view=PamerAvaView()); BOT_SETTINGS["pamer_ava_msg_id"]=msg.id; save_settings()
class CekAvaModal(discord.ui.Modal,title="Cek Avatar Roblox"):
    username=discord.ui.TextInput(label="Username Roblox",placeholder="contoh: 1mrafii",required=True,max_length=20)
    async def on_submit(self,inter):
        await inter.response.defer(ephemeral=True); res=await get_roblox_avatar(self.username.value.strip())
        if not res: await inter.followup.send(f"❌ Username `{self.username.value}` ga ketemu!\n\nCek lagi ya:\n• Jangan pake `@` (contoh bener: `1mrafii` bukan `@1mrafii`)\n• Jangan ada spasi\n• Username Roblox lu, bukan username Discord / IG!",ephemeral=True); return
        e=discord.Embed(title=f"🎮 Avatar Roblox - {res['display_name']}",description=f"🎮 **Username:** `{res['name']}`\n🌟 **Display Name:** `{res['display_name']}`\n🆔 **User ID:** `{res['user_id']}`\n📅 **Akun Dibuat:** `{res['created']}`\n📝 **Bio:** {res['desc']}",color=0xFF00FF); e.set_image(url=res["avatar"]); e.set_footer(text="MZKIX • Cek Avatar Roblox"); await inter.followup.send(embed=e,ephemeral=True)
class PamerAvaModal(discord.ui.Modal,title="Pamer Ava Roblox"):
    username=discord.ui.TextInput(label="Username Roblox Lu",placeholder="contoh: 1mrafii",required=True,max_length=20); caption=discord.ui.TextInput(label="Caption (Opsional)",placeholder="Rate ava gue 1-10 dong puh...",required=False,style=discord.TextStyle.paragraph,max_length=200)
    async def on_submit(self,inter):
        await inter.response.defer(ephemeral=True); res=await get_roblox_avatar(self.username.value.strip())
        if not res: await inter.followup.send(f"❌ Username `{self.username.value}` ga ketemu!\n\nCek lagi ya:\n• Jangan pake `@` (contoh bener: `1mrafii`)\n• Jangan ada spasi!",ephemeral=True); return
        e=discord.Embed(color=0xFF00FF); e.set_author(name=BOT_SETTINGS.get("bot_name","MZKIX"),icon_url=bot.user.display_avatar.url if bot.user else None); e.description=f"✨ **PAMER AVA ROBLOX BARU!**\n\n👤 **Di Pamerin Oleh:** {inter.user.mention}\n🎮 **Username:** `{res['name']}`\n🌟 **Display Name:** `{res['display_name']}`\n🆔 **User ID:** `{res['user_id']}`\n📅 **Akun Dibuat:** `{res['created']}`\n📝 **Bio Roblox:** {res['desc']}\n💬 **Caption:** {self.caption.value or '-'}\n\n────────────────────────\n\n❤️ React kalo suka!\n💬 Komen rate 1-10!"; e.set_image(url=res["avatar"]); e.set_thumbnail(url=inter.user.display_avatar.url); e.set_footer(text="MZKIX • Pamer Ava Roblox"); t=get_ch("ch_pamer_ava"); msg=await t.send(embed=e)
        if BOT_SETTINGS.get("pamer_ava_react"): await msg.add_reaction("❤️"); await msg.add_reaction("🔥"); await msg.add_reaction("⭐")
        await inter.followup.send(f"✅ Ava lu udah dipamerin di {t.mention}!",ephemeral=True)
        try: await refresh_pamer_panel(inter.guild)
        except: pass
class CekAvaPanelView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Cek Avatar Gue",style=discord.ButtonStyle.primary,custom_id="cek_ava_btn",emoji="🎮")
    async def cek_gue(self,inter,btn): await inter.response.send_modal(CekAvaModal())
    @discord.ui.button(label="Cek Avatar Temen",style=discord.ButtonStyle.secondary,custom_id="cek_ava_temen_btn",emoji="👀")
    async def cek_temen(self,inter,btn): await inter.response.send_modal(CekAvaModal())
    @discord.ui.button(label="Pamerin Ava Gue",style=discord.ButtonStyle.success,custom_id="cek_ava_pamer_btn",emoji="✨")
    async def pamer(self,inter,btn):
        btn.emoji=parse_emoji(BOT_SETTINGS.get("emoji_pamer_btn","✨"))
        if not BOT_SETTINGS.get("pamer_ava_on"): await inter.response.send_message("Pamer Ava lagi dimatiin!",ephemeral=True); return
        await inter.response.send_modal(PamerAvaModal())
class PamerAvaView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Pamerin Ava Gue",style=discord.ButtonStyle.primary,custom_id="pamer_ava_btn")
    async def pamer(self,inter,btn):
        btn.emoji=parse_emoji(BOT_SETTINGS.get("emoji_pamer_btn","✨"))
        if not BOT_SETTINGS.get("pamer_ava_on"): await inter.response.send_message("Pamer Ava lagi dimatiin!",ephemeral=True); return
        await inter.response.send_modal(PamerAvaModal())
    @discord.ui.button(label="Cek Avatar Gue",style=discord.ButtonStyle.secondary,custom_id="pamer_ava_cek_btn",emoji="🎮")
    async def cek(self,inter,btn): await inter.response.send_modal(CekAvaModal())
@bot.tree.command(name="setup-cek-ava",description="Kirim Panel Cek Avatar Sticky Di Bawah (Admin)")
async def setup_cek_ava(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    await refresh_cek_ava_panel(inter.guild); await inter.response.send_message(f"✅ Panel Cek Avatar dikirim ke {get_ch('ch_cek_ava').mention}! Panel ini bakal selalu di bawah!",ephemeral=True)
@bot.tree.command(name="setup-pamer-ava",description="Kirim Panel Pamer Ava Sticky (Admin)")
async def setup_pamer_ava(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    await refresh_pamer_panel(inter.guild); await inter.response.send_message(f"✅ Panel Pamer Ava dikirim ke {get_ch('ch_pamer_ava').mention}! Panel ini bakal selalu di bawah!",ephemeral=True)
@bot.tree.command(name="cek-ava",description="Cek avatar Roblox")
async def cek_ava(inter,username:str):
    await inter.response.defer(ephemeral=True); res=await get_roblox_avatar(username.strip())
    if not res: await inter.followup.send(f"❌ Username `{username}` ga ketemu!",ephemeral=True); return
    e=discord.Embed(title=f"🎮 Avatar Roblox - {res['display_name']}",description=f"🎮 **Username:** `{res['name']}`\n🌟 **Display Name:** `{res['display_name']}`\n🆔 **User ID:** `{res['user_id']}`\n📅 **Akun Dibuat:** `{res['created']}`\n📝 **Bio:** {res['desc']}",color=0xFF00FF); e.set_image(url=res["avatar"]); await inter.followup.send(embed=e,ephemeral=True)
def settings_main_embed(inter):
    s=BOT_SETTINGS; e=discord.Embed(title=f"{parse_emoji(s.get('emoji_settings','⚙️'))} SETTING BOT MZKIX • SUPER LENGKAP",description=f"**Kontrol Penuh Dari Discord!**\n\n👋 Welcome: {on_off(s.get('welcome_on'))} | 👋 Goodbye: {on_off(s.get('goodbye_on'))}\n🎫 Ticket: {on_off(s.get('ticket_on'))} | ✅ Verifikasi: {on_off(s.get('verif_on'))}\n🎭 Role: {on_off(s.get('role_on'))} | 🛒 Pricelist: {on_off(s.get('pricelist_on'))}\n🧾 Vouch: {on_off(s.get('vouch_on'))} | ⭐ Testi: {on_off(s.get('testi_on'))}\n👑 Sultan: {on_off(s.get('sultan_on'))} | ✨ Pamer Ava: {on_off(s.get('pamer_ava_on'))}\n🔧 Maintenance: {on_off(s.get('maintenance'))}\n\n🤖 **Nama:** `{s.get('bot_name')}`\n🎮 **Status:** `{s.get('bot_status')}`\n📂 **Pricelist Items:** {len(s.get('pricelist_items',[]))} kategori\n💎 **Visend:** Rp {fmt_rp(s.get('visend_rate',150))}/R$ | 📦 **Vilog:** Rp {fmt_rp(s.get('vilog_rate',130))}/R$\n\n**PILIH MENU DI BAWAH:**\n🟢 Fitur | 📝 Teks | 💰 Harga Pricelist | 🖼️ Gambar | 📂 Channel | 🤖 Bot | 🎨 Warna | 😀 Emoji | 🎛️ Panel Control",color=0x00FF88); e.set_author(name=s.get("bot_name","MZKIX"),icon_url=inter.guild.me.display_avatar.url if inter.guild.me else None); e.set_image(url=s.get("banner_main",BANNER_MAIN)); e.set_footer(text="MZKIX • Setting Super Lengkap • Admin Only"); return e
class GenericTextModal(discord.ui.Modal):
    def __init__(self,key,label,title): self.key=key; super().__init__(title=title); self.input=discord.ui.TextInput(label=label,default=str(BOT_SETTINGS.get(key,"")),required=True,style=discord.TextStyle.paragraph,max_length=1000); self.add_item(self.input)
    async def on_submit(self,inter): BOT_SETTINGS[self.key]=self.input.value; save_settings(); await inter.response.send_message(f"✅ `{self.key}` diganti!",ephemeral=True)
class GenericSingleModal(discord.ui.Modal):
    def __init__(self,key,label,title): self.key=key; super().__init__(title=title); self.input=discord.ui.TextInput(label=label,default=str(BOT_SETTINGS.get(key,"")),required=True,max_length=200); self.add_item(self.input)
    async def on_submit(self,inter):
        BOT_SETTINGS[self.key]=self.input.value; save_settings()
        if self.key=="bot_status": await inter.client.change_presence(activity=discord.Game(name=self.input.value))
        await inter.response.send_message(f"✅ `{self.key}` diganti jadi: `{self.input.value}`",ephemeral=True)
class GenericHargaModal(discord.ui.Modal):
    def __init__(self,key,label,title): self.key=key; super().__init__(title=title); self.input=discord.ui.TextInput(label=label,default=str(BOT_SETTINGS.get(key,0)),required=True,max_length=20); self.add_item(self.input)
    async def on_submit(self,inter):
        try: BOT_SETTINGS[self.key]=int(self.input.value.replace(".","").replace(",","").replace("Rp","").strip()); save_settings(); await inter.response.send_message(f"✅ Harga `{self.key}` diganti jadi Rp {fmt_rp(BOT_SETTINGS[self.key])}!",ephemeral=True)
        except: await inter.response.send_message("❌ Harus angka! Contoh: 15000",ephemeral=True)
class GenericChannelModal(discord.ui.Modal):
    def __init__(self,key,label,title): self.key=key; super().__init__(title=title); self.input=discord.ui.TextInput(label=label,default=str(BOT_SETTINGS.get(key,"")),required=True,max_length=30); self.add_item(self.input)
    async def on_submit(self,inter):
        try: BOT_SETTINGS[self.key]=int(self.input.value.strip()); save_settings(); await inter.response.send_message(f"✅ Channel `{self.key}` diganti ke <#{BOT_SETTINGS[self.key]}>!",ephemeral=True)
        except: await inter.response.send_message("❌ ID harus angka!",ephemeral=True)
class FiturView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    async def tog(self,inter,key): BOT_SETTINGS[key]=not BOT_SETTINGS.get(key,True); save_settings(); await inter.response.edit_message(embed=settings_main_embed(inter),view=SettingsMainView())
    @discord.ui.button(label="Welcome ON/OFF",style=discord.ButtonStyle.primary,emoji="👋")
    async def a1(self,i,b): await self.tog(i,"welcome_on")
    @discord.ui.button(label="Goodbye ON/OFF",style=discord.ButtonStyle.primary,emoji="👋")
    async def a2(self,i,b): await self.tog(i,"goodbye_on")
    @discord.ui.button(label="Ticket ON/OFF",style=discord.ButtonStyle.primary,emoji="🎫")
    async def a3(self,i,b): await self.tog(i,"ticket_on")
    @discord.ui.button(label="Verifikasi ON/OFF",style=discord.ButtonStyle.primary,emoji="✅")
    async def a4(self,i,b): await self.tog(i,"verif_on")
    @discord.ui.button(label="Role ON/OFF",style=discord.ButtonStyle.primary,emoji="🎭")
    async def a5(self,i,b): await self.tog(i,"role_on")
    @discord.ui.button(label="Pricelist ON/OFF",style=discord.ButtonStyle.primary,emoji="🛒")
    async def a6(self,i,b): await self.tog(i,"pricelist_on")
    @discord.ui.button(label="Vouch ON/OFF",style=discord.ButtonStyle.secondary,emoji="🧾")
    async def a7(self,i,b): await self.tog(i,"vouch_on")
    @discord.ui.button(label="Testi ON/OFF",style=discord.ButtonStyle.secondary,emoji="⭐")
    async def a8(self,i,b): await self.tog(i,"testi_on")
    @discord.ui.button(label="Sultan ON/OFF",style=discord.ButtonStyle.secondary,emoji="👑")
    async def a9(self,i,b): await self.tog(i,"sultan_on")
    @discord.ui.button(label="Pamer Ava ON/OFF",style=discord.ButtonStyle.secondary,emoji="✨")
    async def a10(self,i,b): await self.tog(i,"pamer_ava_on")
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
class TeksView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Judul Welcome",style=discord.ButtonStyle.primary,emoji="👋")
    async def t1(self,i,b): await i.response.send_modal(GenericTextModal("welcome_title","Judul Welcome Baru","Edit Judul Welcome"))
    @discord.ui.button(label="Deskripsi Welcome",style=discord.ButtonStyle.primary,emoji="👋")
    async def t2(self,i,b): await i.response.send_modal(GenericTextModal("welcome_desc","Deskripsi Welcome Baru","Edit Deskripsi Welcome"))
    @discord.ui.button(label="Judul Goodbye",style=discord.ButtonStyle.primary,emoji="👋")
    async def t3(self,i,b): await i.response.send_modal(GenericTextModal("goodbye_title","Judul Goodbye Baru","Edit Judul Goodbye"))
    @discord.ui.button(label="Judul Ticket",style=discord.ButtonStyle.success,emoji="🎫")
    async def t7(self,i,b): await i.response.send_modal(GenericTextModal("ticket_title","Judul Ticket Baru","Edit Ticket"))
    @discord.ui.button(label="Judul Cek Ava",style=discord.ButtonStyle.primary,emoji="🎮")
    async def t9(self,i,b): await i.response.send_modal(GenericTextModal("cek_ava_title","Judul Cek Ava Baru","Edit Cek Ava"))
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
class PricelistManageView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Set Harga Visend / R$ (Auto Semua)",style=discord.ButtonStyle.success,emoji="💎")
    async def set_visend(self,inter,btn):
        class RateModal(discord.ui.Modal,title="Set Harga Visend Per 1 R$"):
            rate=discord.ui.TextInput(label="Harga Visend per 1 R$ (Angka aja)",placeholder="Contoh: 150",default=str(BOT_SETTINGS.get("visend_rate",150)),required=True,max_length=10)
            async def on_submit(self,inn):
                try: r=int(self.rate.value.replace(".","").replace(",","").replace("Rp","").strip())
                except: await inn.response.send_message("❌ Harus angka!",ephemeral=True); return
                BOT_SETTINGS["visend_rate"]=r; refresh_robux_prices(); await inn.response.send_message(f"✅ Harga Visend di-set jadi Rp {fmt_rp(r)} / R$!\n\nAuto ke-update:\n• Visend 50 R$ = Rp {fmt_rp(50*r)}\n• Visend 500 R$ = Rp {fmt_rp(500*r)}\n• Visend 1000 R$ = Rp {fmt_rp(1000*r)}\n• Visend 10000 R$ = Rp {fmt_rp(10000*r)}\n\nCek di dropdown Pricelist!",ephemeral=True)
        await inter.response.send_modal(RateModal())
    @discord.ui.button(label="Set Harga Vilog / R$ (Auto Semua)",style=discord.ButtonStyle.success,emoji="📦")
    async def set_vilog(self,inter,btn):
        class RateModal2(discord.ui.Modal,title="Set Harga Vilog Per 1 R$"):
            rate=discord.ui.TextInput(label="Harga Vilog per 1 R$ (Angka aja)",placeholder="Contoh: 130",default=str(BOT_SETTINGS.get("vilog_rate",130)),required=True,max_length=10)
            async def on_submit(self,inn):
                try: r=int(self.rate.value.replace(".","").replace(",","").replace("Rp","").strip())
                except: await inn.response.send_message("❌ Harus angka!",ephemeral=True); return
                BOT_SETTINGS["vilog_rate"]=r; refresh_robux_prices(); await inn.response.send_message(f"✅ Harga Vilog di-set jadi Rp {fmt_rp(r)} / R$!\n\nAuto ke-update:\n• Vilog 500 R$ = Rp {fmt_rp(500*r)}\n• Vilog 1000 R$ = Rp {fmt_rp(1000*r)}\n• Vilog 10000 R$ = Rp {fmt_rp(10000*r)}\n\nCek di dropdown Pricelist!",ephemeral=True)
        await inter.response.send_modal(RateModal2())
    @discord.ui.button(label="Tambah Kategori Pricelist",style=discord.ButtonStyle.success,emoji="➕")
    async def add_cat(self,inter,btn):
        class AddCat(discord.ui.Modal,title="Tambah Kategori Pricelist"):
            key=discord.ui.TextInput(label="Key (huruf kecil, tanpa spasi)",placeholder="contoh: nitro",required=True,max_length=20); label=discord.ui.TextInput(label="Nama Kategori",placeholder="Contoh: Nitro Discord",required=True,max_length=50); emoji=discord.ui.TextInput(label="Emoji (Bisa Nitro <:nama:id>)",placeholder="💎 atau <:nitro:123456>",required=False,max_length=100)
            async def on_submit(self,inn):
                key=self.key.value.lower().replace(" ","_")
                if any(c["key"]==key for c in BOT_SETTINGS.get("pricelist_items",[])): await inn.response.send_message("❌ Key udah ada!",ephemeral=True); return
                BOT_SETTINGS.setdefault("pricelist_items",[]).append({"key":key,"label":self.label.value,"emoji":self.emoji.value or "💎","items":[]}); save_settings(); await inn.response.send_message(f"✅ Kategori `{self.label.value}` ditambahkan!",ephemeral=True)
        await inter.response.send_modal(AddCat())
    @discord.ui.button(label="Tambah Harga Ke Kategori",style=discord.ButtonStyle.primary,emoji="💰")
    async def add_price(self,inter,btn):
        class AddPrice(discord.ui.Modal,title="Tambah Harga"):
            kat=discord.ui.TextInput(label="Key Kategori (contoh: robux)",placeholder="robux / nitro / plus",required=True,max_length=20); nama=discord.ui.TextInput(label="Nama Harga",placeholder="Contoh: Nitro 1 Bulan",required=True,max_length=50); harga=discord.ui.TextInput(label="Harga (Angka aja)",placeholder="15000",required=True,max_length=15)
            async def on_submit(self,inn):
                cat=next((c for c in BOT_SETTINGS.get("pricelist_items",[]) if c["key"]==self.kat.value.lower().strip()),None)
                if not cat: await inn.response.send_message(f"❌ Kategori `{self.kat.value}` ga ketemu!",ephemeral=True); return
                try: h=int(self.harga.value.replace(".","").replace(",","").replace("Rp","").strip())
                except: await inn.response.send_message("❌ Harga harus angka!",ephemeral=True); return
                cat.setdefault("items",[]).append({"name":self.nama.value,"price":h}); save_settings(); await inn.response.send_message(f"✅ Harga `{self.nama.value} - Rp {fmt_rp(h)}` ditambahkan ke `{cat['label']}`!",ephemeral=True)
        await inter.response.send_modal(AddPrice())
    @discord.ui.button(label="Edit Harga",style=discord.ButtonStyle.primary,emoji="✏️")
    async def edit_price(self,inter,btn):
        class EditPrice(discord.ui.Modal,title="Edit Harga"):
            kat=discord.ui.TextInput(label="Key Kategori",placeholder="robux",required=True,max_length=20); nama=discord.ui.TextInput(label="Nama Harga Yang Mau Diedit",placeholder="Visend 500 R$",required=True,max_length=50); harga=discord.ui.TextInput(label="Harga Baru (Angka aja)",placeholder="75000",required=True,max_length=15)
            async def on_submit(self,inn):
                cat=next((c for c in BOT_SETTINGS.get("pricelist_items",[]) if c["key"]==self.kat.value.lower().strip()),None)
                if not cat: await inn.response.send_message("❌ Kategori ga ketemu!",ephemeral=True); return
                it=next((x for x in cat.get("items",[]) if x["name"].lower()==self.nama.value.lower().strip()),None)
                if not it: await inn.response.send_message("❌ Nama harga ga ketemu!",ephemeral=True); return
                try: it["price"]=int(self.harga.value.replace(".","").replace(",","").replace("Rp","").strip())
                except: await inn.response.send_message("❌ Harga harus angka!",ephemeral=True); return
                save_settings(); await inn.response.send_message(f"✅ Harga `{it['name']}` diganti jadi Rp {fmt_rp(it['price'])}!",ephemeral=True)
        await inter.response.send_modal(EditPrice())
    @discord.ui.button(label="Hapus Harga",style=discord.ButtonStyle.danger,emoji="🗑️")
    async def del_price(self,inter,btn):
        class DelPrice(discord.ui.Modal,title="Hapus Harga"):
            kat=discord.ui.TextInput(label="Key Kategori",placeholder="robux",required=True,max_length=20); nama=discord.ui.TextInput(label="Nama Harga Yang Mau Dihapus",placeholder="Visend 500 R$",required=True,max_length=50)
            async def on_submit(self,inn):
                cat=next((c for c in BOT_SETTINGS.get("pricelist_items",[]) if c["key"]==self.kat.value.lower().strip()),None)
                if not cat: await inn.response.send_message("❌ Kategori ga ketemu!",ephemeral=True); return
                before=len(cat.get("items",[])); cat["items"]=[x for x in cat.get("items",[]) if x["name"].lower()!=self.nama.value.lower().strip()]
                if len(cat["items"])==before: await inn.response.send_message("❌ Nama harga ga ketemu!",ephemeral=True); return
                save_settings(); await inn.response.send_message(f"✅ Harga `{self.nama.value}` dihapus!",ephemeral=True)
        await inter.response.send_modal(DelPrice())
    @discord.ui.button(label="Hapus Kategori",style=discord.ButtonStyle.danger,emoji="🗑️")
    async def del_cat(self,inter,btn):
        class DelCat(discord.ui.Modal,title="Hapus Kategori"):
            kat=discord.ui.TextInput(label="Key Kategori Yang Mau Dihapus",placeholder="nitro",required=True,max_length=20)
            async def on_submit(self,inn):
                before=len(BOT_SETTINGS.get("pricelist_items",[])); BOT_SETTINGS["pricelist_items"]=[c for c in BOT_SETTINGS.get("pricelist_items",[]) if c["key"]!=self.kat.value.lower().strip()]
                if len(BOT_SETTINGS["pricelist_items"])==before: await inn.response.send_message("❌ Kategori ga ketemu!",ephemeral=True); return
                save_settings(); await inn.response.send_message(f"✅ Kategori `{self.kat.value}` dihapus!",ephemeral=True)
        await inter.response.send_modal(DelCat())
    @discord.ui.button(label="Lihat Semua Harga",style=discord.ButtonStyle.secondary,emoji="👀")
    async def lihat(self,inter,btn):
        txt="**📋 SEMUA HARGA PRICELIST:**\n\n"
        for c in BOT_SETTINGS.get("pricelist_items",[]):
            txt+=f"**{parse_emoji(c.get('emoji','💎'))} {c['label']}** (`key: {c['key']}`)\n"
            for it in c.get("items",[]): txt+=f"• {it['name']} - Rp {fmt_rp(it['price'])}\n"
            txt+="\n"
        await inter.response.send_message(txt,ephemeral=True)
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,inter,btn): await inter.response.edit_message(embed=settings_main_embed(inter),view=SettingsMainView())
class GambarView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Ganti Banner Utama",style=discord.ButtonStyle.primary,emoji="🖼️")
    async def g1(self,i,b): await i.response.send_modal(GenericSingleModal("banner_main","Link Banner Utama Baru","Ganti Banner Utama"))
    @discord.ui.button(label="Ganti Banner Pricelist",style=discord.ButtonStyle.primary,emoji="🖼️")
    async def g2(self,i,b): await i.response.send_modal(GenericSingleModal("banner_pricelist","Link Banner Pricelist Baru","Ganti Banner Pricelist"))
    @discord.ui.button(label="Ganti QRIS",style=discord.ButtonStyle.success,emoji="💳")
    async def g3(self,i,b): await i.response.send_modal(GenericSingleModal("qris","Link QRIS Baru","Ganti QRIS"))
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
class ChannelView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Channel Welcome",style=discord.ButtonStyle.primary,emoji="👋")
    async def c1(self,i,b): await i.response.send_modal(GenericChannelModal("ch_welcome","ID Channel Welcome Baru","Ganti Channel Welcome"))
    @discord.ui.button(label="Channel Ticket",style=discord.ButtonStyle.secondary,emoji="🎫")
    async def c2(self,i,b): await i.response.send_modal(GenericChannelModal("ch_ticket","ID Channel Ticket Baru","Ganti Channel Ticket"))
    @discord.ui.button(label="Channel Pricelist",style=discord.ButtonStyle.secondary,emoji="🛒")
    async def c3(self,i,b): await i.response.send_modal(GenericChannelModal("ch_pricelist","ID Channel Pricelist Baru","Ganti Channel Pricelist"))
    @discord.ui.button(label="Channel Logs",style=discord.ButtonStyle.secondary,emoji="📋")
    async def c4(self,i,b): await i.response.send_modal(GenericChannelModal("ch_logs","ID Channel Logs Baru","Ganti Channel Logs"))
    @discord.ui.button(label="Channel Reputation",style=discord.ButtonStyle.success,emoji="⭐")
    async def c5(self,i,b): await i.response.send_modal(GenericChannelModal("ch_reputation","ID Channel Reputation Baru","Ganti Channel Reputation"))
    @discord.ui.button(label="Channel Vouch",style=discord.ButtonStyle.success,emoji="🧾")
    async def c6(self,i,b): await i.response.send_modal(GenericChannelModal("ch_vouch","ID Channel Vouch Baru","Ganti Channel Vouch"))
    @discord.ui.button(label="Channel Sultan",style=discord.ButtonStyle.success,emoji="👑")
    async def c7(self,i,b): await i.response.send_modal(GenericChannelModal("ch_sultan","ID Channel Sultan Baru","Ganti Channel Sultan"))
    @discord.ui.button(label="Channel Cek Ava",style=discord.ButtonStyle.primary,emoji="🎮")
    async def c8(self,i,b): await i.response.send_modal(GenericChannelModal("ch_cek_ava","ID Channel Cek Ava Baru","Ganti Channel Cek Ava"))
    @discord.ui.button(label="Channel Pamer Ava",style=discord.ButtonStyle.success,emoji="✨")
    async def c9(self,i,b): await i.response.send_modal(GenericChannelModal("ch_pamer_ava","ID Channel Pamer Ava Baru","Ganti Channel Pamer Ava"))
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
class BotView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Ganti Nama Bot",style=discord.ButtonStyle.primary,emoji="🤖")
    async def b1(self,i,b): await i.response.send_modal(GenericSingleModal("bot_name","Nama Bot Baru","Ganti Nama Bot"))
    @discord.ui.button(label="Ganti Status Bot",style=discord.ButtonStyle.primary,emoji="🎮")
    async def b2(self,i,b): await i.response.send_modal(GenericSingleModal("bot_status","Status Bot Baru","Ganti Status Bot"))
    @discord.ui.button(label="Ganti Footer",style=discord.ButtonStyle.primary,emoji="📝")
    async def b3(self,i,b): await i.response.send_modal(GenericSingleModal("bot_footer","Footer Baru","Ganti Footer"))
    @discord.ui.button(label="Ganti Auto Delete Ticket",style=discord.ButtonStyle.success,emoji="⏱️")
    async def b4(self,i,b): await i.response.send_modal(GenericHargaModal("auto_delete_ticket","Detik Auto Delete Ticket","Ganti Auto Delete"))
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
class WarnaView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Warna Utama",style=discord.ButtonStyle.primary,emoji="🎨")
    async def w1(self,i,b): await i.response.send_modal(GenericSingleModal("bot_color","Warna Hex Utama (0x2B1A4D)","Edit Warna Utama"))
    @discord.ui.button(label="Warna Pricelist",style=discord.ButtonStyle.primary,emoji="🛒")
    async def w2(self,i,b): await i.response.send_modal(GenericSingleModal("bot_color_pricelist","Warna Hex Pricelist","Edit Warna Pricelist"))
    @discord.ui.button(label="Warna Ticket",style=discord.ButtonStyle.primary,emoji="🎫")
    async def w3(self,i,b): await i.response.send_modal(GenericSingleModal("bot_color_ticket","Warna Hex Ticket","Edit Warna Ticket"))
    @discord.ui.button(label="Warna Welcome",style=discord.ButtonStyle.primary,emoji="👋")
    async def w4(self,i,b): await i.response.send_modal(GenericSingleModal("bot_color_welcome","Warna Hex Welcome","Edit Warna Welcome"))
    @discord.ui.button(label="Warna Vouch",style=discord.ButtonStyle.primary,emoji="🧾")
    async def w5(self,i,b): await i.response.send_modal(GenericSingleModal("bot_color_vouch","Warna Hex Vouch","Edit Warna Vouch"))
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
class EmojiView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Emoji Semua Panel",style=discord.ButtonStyle.primary,emoji="🎨")
    async def e1(self,inter,btn):
        class EmojiPanelModal(discord.ui.Modal,title="Ganti Emoji Semua Panel - Bisa Nitro"):
            welcome=discord.ui.TextInput(label="Emoji Welcome (Bisa Nitro)",default=str(BOT_SETTINGS.get("emoji_welcome","👋")),required=False,max_length=100); verif=discord.ui.TextInput(label="Emoji Verifikasi",default=str(BOT_SETTINGS.get("emoji_verif","✅")),required=False,max_length=100); role=discord.ui.TextInput(label="Emoji Role",default=str(BOT_SETTINGS.get("emoji_role","🎭")),required=False,max_length=100); pricelist=discord.ui.TextInput(label="Emoji Pricelist",default=str(BOT_SETTINGS.get("emoji_pricelist","🛒")),required=False,max_length=100); ticket=discord.ui.TextInput(label="Emoji Ticket",default=str(BOT_SETTINGS.get("emoji_ticket","🎫")),required=False,max_length=100)
            async def on_submit(self,inn):
                for k,v in [("emoji_welcome",self.welcome.value),("emoji_verif",self.verif.value),("emoji_role",self.role.value),("emoji_pricelist",self.pricelist.value),("emoji_ticket",self.ticket.value)]:
                    if v: BOT_SETTINGS[k]=v
                save_settings(); await inn.response.send_message("✅ Emoji semua panel diganti! Ga error walau pake emoji nitro!",ephemeral=True)
        await inter.response.send_modal(EmojiPanelModal())
    @discord.ui.button(label="Emoji Tombol Ticket",style=discord.ButtonStyle.primary,emoji="🎫")
    async def e2(self,inter,btn):
        class EmojiTicketModal(discord.ui.Modal,title="Ganti Emoji Tombol Ticket - Bisa Nitro"):
            tutup=discord.ui.TextInput(label="Emoji Tutup Tiket",default=str(BOT_SETTINGS.get("emoji_tutup","🔒")),required=False,max_length=100); klaim=discord.ui.TextInput(label="Emoji Klaim Tiket",default=str(BOT_SETTINGS.get("emoji_klaim","🛡️")),required=False,max_length=100); done=discord.ui.TextInput(label="Emoji Done",default=str(BOT_SETTINGS.get("emoji_done","✅")),required=False,max_length=100); buka=discord.ui.TextInput(label="Emoji Buka Ticket",default=str(BOT_SETTINGS.get("emoji_buka_ticket","🎫")),required=False,max_length=100)
            async def on_submit(self,inn):
                for k,v in [("emoji_tutup",self.tutup.value),("emoji_klaim",self.klaim.value),("emoji_done",self.done.value),("emoji_buka_ticket",self.buka.value)]:
                    if v: BOT_SETTINGS[k]=v
                save_settings(); await inn.response.send_message("✅ Emoji tombol ticket diganti! Aman pake emoji nitro!",ephemeral=True)
        await inter.response.send_modal(EmojiTicketModal())
    @discord.ui.button(label="Emoji Kategori Pricelist",style=discord.ButtonStyle.success,emoji="🛒")
    async def e4(self,inter,btn):
        class EmojiPriceModal(discord.ui.Modal,title="Ganti Emoji Kategori Pricelist - Bisa Nitro"):
            kat=discord.ui.TextInput(label="Key Kategori (contoh: robux)",placeholder="robux",required=True,max_length=20); emoji=discord.ui.TextInput(label="Emoji Baru (Bisa Nitro <:nama:id>)",placeholder="<:robux:123456> atau 💎",required=True,max_length=100)
            async def on_submit(self,inn):
                cat=next((c for c in BOT_SETTINGS.get("pricelist_items",[]) if c["key"]==self.kat.value.lower().strip()),None)
                if not cat: await inn.response.send_message("❌ Kategori ga ketemu!",ephemeral=True); return
                cat["emoji"]=self.emoji.value; save_settings(); await inn.response.send_message(f"✅ Emoji kategori `{cat['label']}` diganti!",ephemeral=True)
        await inter.response.send_modal(EmojiPriceModal())
    @discord.ui.button(label="Balik",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
class PanelControlView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Edit Panel (Judul + Deskripsi + Emoji + Warna)",style=discord.ButtonStyle.primary,emoji="✏️")
    async def edit_panel(self,inter,btn):
        class EditPanelModal(discord.ui.Modal,title="Edit Panel - Super Lengkap"):
            panel=discord.ui.TextInput(label="Nama Panel (welcome/ticket/pricelist/vouch/sultan)",placeholder="ticket",required=True,max_length=20); judul=discord.ui.TextInput(label="Judul Baru",placeholder="OPEN TICKET • MZKIX",required=False,max_length=100); desc=discord.ui.TextInput(label="Deskripsi Baru",placeholder="Klik Buka Ticket di bawah!",required=False,style=discord.TextStyle.paragraph,max_length=1000); emoji=discord.ui.TextInput(label="Emoji Panel (Bisa Nitro <:nama:id>)",placeholder="<:ticket:123456> atau 🎫",required=False,max_length=100); warna=discord.ui.TextInput(label="Warna Hex (0xFFD700)",placeholder="0xFFD700",required=False,max_length=20)
            async def on_submit(self,inn):
                key=self.panel.value.lower().strip()
                if key not in BOT_SETTINGS.get("panel_titles",{}): await inn.response.send_message(f"❌ Panel `{key}` ga ada!",ephemeral=True); return
                if self.judul.value: BOT_SETTINGS["panel_titles"][key]=self.judul.value
                if self.desc.value: BOT_SETTINGS["panel_descs"][key]=self.desc.value
                if self.emoji.value: BOT_SETTINGS[f"emoji_{key}"]=self.emoji.value
                if self.warna.value: BOT_SETTINGS["bot_color"]=self.warna.value
                save_settings(); await inn.response.send_message(f"✅ Panel `{key}` berhasil di-update!",ephemeral=True)
        await inter.response.send_modal(EditPanelModal())
    @discord.ui.button(label="Ganti Channel Panel",style=discord.ButtonStyle.secondary,emoji="🔄")
    async def ganti_ch(self,inter,btn):
        class GantiChModal(discord.ui.Modal,title="Ganti Channel Panel"):
            panel=discord.ui.TextInput(label="Nama Panel (welcome/ticket/vouch)",placeholder="vouch",required=True); ch_id=discord.ui.TextInput(label="ID Channel Baru",placeholder="1576401040511737866",required=True)
            async def on_submit(self,inn):
                key=self.panel.value.lower().strip(); mp={"welcome":"ch_welcome","goodbye":"ch_goodbye","verifikasi":"ch_verifikasi","role":"ch_role","pricelist":"ch_pricelist","ticket":"ch_ticket","logs":"ch_logs","sultan":"ch_sultan","reputation":"ch_reputation","vouch":"ch_vouch","pamer_ava":"ch_pamer_ava","cek_ava":"ch_cek_ava","settings":"ch_settings"}
                if key not in mp: await inn.response.send_message("❌ Panel ga ada!",ephemeral=True); return
                try: BOT_SETTINGS[mp[key]]=int(self.ch_id.value.strip())
                except: await inn.response.send_message("❌ ID harus angka!",ephemeral=True); return
                save_settings(); await inn.response.send_message(f"✅ Panel `{key}` pindah ke <#{BOT_SETTINGS[mp[key]]}>!",ephemeral=True)
        await inter.response.send_modal(GantiChModal())
    @discord.ui.button(label="Lihat Semua Panel",style=discord.ButtonStyle.secondary,emoji="👀")
    async def lihat(self,inter,btn):
        txt="**📋 Daftar Panel MZKIX:**\n\n"
        for k in BOT_SETTINGS.get("panel_titles",{}):
            mp={"welcome":"ch_welcome","goodbye":"ch_goodbye","verifikasi":"ch_verifikasi","role":"ch_role","pricelist":"ch_pricelist","ticket":"ch_ticket","logs":"ch_logs","sultan":"ch_sultan","reputation":"ch_reputation","vouch":"ch_vouch","pamer_ava":"ch_pamer_ava","cek_ava":"ch_cek_ava","settings":"ch_settings"}; ch=inter.guild.get_channel(BOT_SETTINGS.get(mp.get(k,""),0)); txt+=f"• {parse_emoji(BOT_SETTINGS.get(f'emoji_{k}','📌'))} **{BOT_SETTINGS['panel_titles'][k]}** -> {ch.mention if ch else 'Ga ketemu'}\n"
        await inter.response.send_message(txt,ephemeral=True)
    @discord.ui.button(label="Balik Ke Settings",style=discord.ButtonStyle.danger,emoji="⬅️")
    async def back(self,inter,btn): await inter.response.edit_message(embed=settings_main_embed(inter),view=SettingsMainView())
class SettingsMainView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Fitur ON/OFF",style=discord.ButtonStyle.primary,emoji="🟢")
    async def m1(self,i,b): e=discord.Embed(title="🟢 SETTING FITUR ON/OFF",description="Klik tombol di bawah untuk ON/OFF fitur!",color=0x00FF88); await i.response.edit_message(embed=e,view=FiturView())
    @discord.ui.button(label="Edit Teks",style=discord.ButtonStyle.primary,emoji="📝")
    async def m2(self,i,b): e=discord.Embed(title="📝 EDIT TEKS",description="Ganti semua teks dari sini!",color=0x00AAFF); await i.response.edit_message(embed=e,view=TeksView())
    @discord.ui.button(label="Harga Pricelist (Tambah/Edit/Hapus)",style=discord.ButtonStyle.primary,emoji="💰")
    async def m3(self,i,b): e=discord.Embed(title="💰 HARGA PRICELIST - FULL KONTROL",description="Tambah kategori baru, tambah harga baru, edit harga, hapus harga, hapus kategori, semua dari sini!",color=0xFFD700); await i.response.edit_message(embed=e,view=PricelistManageView())
    @discord.ui.button(label="Edit Gambar",style=discord.ButtonStyle.secondary,emoji="🖼️")
    async def m4(self,i,b): e=discord.Embed(title="🖼️ EDIT GAMBAR & QRIS",description="Ganti Banner, QRIS dari sini!",color=0xFF00FF); await i.response.edit_message(embed=e,view=GambarView())
    @discord.ui.button(label="Edit Channel",style=discord.ButtonStyle.secondary,emoji="📂")
    async def m5(self,i,b): e=discord.Embed(title="📂 EDIT CHANNEL ID",description="Pindahin panel ke channel lain tanpa buka kode!",color=0x9B59B6); await i.response.edit_message(embed=e,view=ChannelView())
    @discord.ui.button(label="Edit Bot",style=discord.ButtonStyle.success,emoji="🤖")
    async def m6(self,i,b): e=discord.Embed(title="🤖 EDIT BOT",description="Ganti Nama Bot, Status, Footer, Auto Delete dari sini!",color=0x00FF88); await i.response.edit_message(embed=e,view=BotView())
    @discord.ui.button(label="Edit Warna Semua",style=discord.ButtonStyle.secondary,emoji="🎨")
    async def m7(self,i,b): e=discord.Embed(title="🎨 EDIT WARNA SEMUA PANEL",description="Ganti warna embed semua panel dari sini!",color=0xFF00FF); await i.response.edit_message(embed=e,view=WarnaView())
    @discord.ui.button(label="Edit Emoji Semua (Bisa Nitro)",style=discord.ButtonStyle.secondary,emoji="😀")
    async def m_emoji(self,i,b): e=discord.Embed(title="😀 EDIT EMOJI SEMUA - BISA NITRO",description="Ganti emoji semua panel & tombol, bisa pake emoji nitro `<:nama:id>` atau `<a:nama:id>`, ga error!",color=0xFF00FF); await i.response.edit_message(embed=e,view=EmojiView())
    @discord.ui.button(label="Panel Control Super Lengkap",style=discord.ButtonStyle.primary,emoji="🎛️")
    async def m_panel(self,i,b): e=discord.Embed(title="🎛️ PANEL CONTROL SUPER LENGKAP",description="Edit panel: Judul + Deskripsi + Emoji (Nitro) + Warna + Channel, semua dari sini!",color=0xFFD700); await i.response.edit_message(embed=e,view=PanelControlView())
    @discord.ui.button(label="Edit Maintenance",style=discord.ButtonStyle.danger,emoji="🔧")
    async def m_maint(self,i,b): await i.response.send_modal(GenericTextModal("maintenance_msg","Pesan Maintenance Baru","Edit Maintenance Msg"))
    @discord.ui.button(label="Maintenance ON/OFF",style=discord.ButtonStyle.danger,emoji="🔧")
    async def m8(self,i,b): BOT_SETTINGS["maintenance"]=not BOT_SETTINGS.get("maintenance",False); save_settings(); await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
    @discord.ui.button(label="Refresh",style=discord.ButtonStyle.secondary,emoji="🔄")
    async def m9(self,i,b): await i.response.edit_message(embed=settings_main_embed(i),view=SettingsMainView())
    @discord.ui.button(label="Reset Semua",style=discord.ButtonStyle.danger,emoji="⚠️")
    async def m10(self,i,b): global BOT_SETTINGS; BOT_SETTINGS=DEFAULT_SETTINGS.copy(); save_settings(); await i.response.send_message("⚠️ Semua setting di-reset! Ketik `/setup-settings` lagi!",ephemeral=True)
@bot.tree.command(name="setup-settings",description="Kirim Panel Setting Super Lengkap (Admin)")
async def setup_settings(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    ch=get_ch("ch_settings"); await ch.send(embed=settings_main_embed(inter),view=SettingsMainView()); await inter.response.send_message(f"✅ Panel Setting dikirim ke {ch.mention}!",ephemeral=True)
@bot.tree.command(name="settings",description="Buka Panel Setting (Admin)")
async def settings_cmd(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    await inter.response.send_message(embed=settings_main_embed(inter),view=SettingsMainView(),ephemeral=True)
@bot.tree.command(name="panel",description="Control Panel Super Lengkap (Admin)")
async def panel_cmd(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    e=mzkix_embed("🎛️ CONTROL PANEL MZKIX • SUPER LENGKAP","Edit semua panel dari sini!\n\n✏️ Edit Panel: Judul + Deskripsi + Emoji (Nitro) + Warna + Banner\n🔄 Ganti Channel Panel\n👀 Lihat Semua Panel",color=0xFFD700); await inter.response.send_message(embed=e,view=PanelControlView(),ephemeral=True)
@bot.tree.command(name="kirim-control-panel",description="Kirim Control Panel (Admin)")
async def kirim_control(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    e=mzkix_embed("🎛️ CONTROL PANEL MZKIX • SUPER LENGKAP","**Edit semua panel langsung dari Discord!**\n\n1. Pencet Edit Panel\n2. Isi Judul, Deskripsi, Emoji (Bisa Nitro), Warna, Banner\n3. Submit -> Panel auto ke-update!",color=0xFFD700); t=get_ch("ch_control"); await t.send(embed=e,view=PanelControlView()); await inter.response.send_message(f"✅ Control Panel dikirim ke {t.mention}!",ephemeral=True)
@bot.tree.command(name="ping",description="Cek ping bot")
async def ping_cmd(inter): await inter.response.send_message(f"🏓 Pong! Ping: `{round(bot.latency*1000)}ms`",ephemeral=True)
@bot.tree.command(name="serverinfo",description="Lihat info server")
async def serverinfo(inter):
    g=inter.guild; e=mzkix_embed("🏰 INFO SERVER MZKIX",f"**Nama:** {g.name}\n**ID:** {g.id}\n**Member:** {g.member_count}\n**Dibuat:** {g.created_at.strftime('%d/%m/%Y')}\n**Owner:** {g.owner.mention if g.owner else '-'}",color=0x00AAFF)
    if g.icon: e.set_thumbnail(url=g.icon.url)
    await inter.response.send_message(embed=e,ephemeral=True)
@bot.tree.command(name="userinfo",description="Lihat info member")
async def userinfo(inter,member:discord.Member=None):
    m=member or inter.user; e=mzkix_embed(f"👤 INFO {m.display_name}",f"**Username:** {m.name}\n**Display:** {m.display_name}\n**ID:** {m.id}\n**Join:** {m.joined_at.strftime('%d/%m/%Y %H:%M') if m.joined_at else '-'}\n**Akun Dibuat:** {m.created_at.strftime('%d/%m/%Y')}",color=0xFFD700); e.set_thumbnail(url=m.display_avatar.url); await inter.response.send_message(embed=e,ephemeral=True)
@bot.tree.command(name="help-mzkix",description="Lihat semua command")
async def help_mzkix(inter):
    e=mzkix_embed("📖 HELP MZKIX • SEMUA COMMAND","**🛒 SETUP (Admin):**\n`/setup-ticket` `/kirim-pricelist` `/setup-top-sultan` `/setup-settings` `/kirim-control-panel` `/panel` `/setup-pamer-ava` `/setup-cek-ava` `/setup-verifikasi` `/setup-role`\n\n**🎮 MEMBER:**\n`/cek-ava` `/vouch-buyer` `/top-sultan` `/ping` `/serverinfo` `/userinfo`\n\n**⭐ ADMIN:**\n`/testi` `/vouch` `/sultan-add` `/test-welcome` `/test-goodbye`\n\n**⚙️ SETTING:**\n`/settings` - Panel Setting\n`/panel` - Panel Control",color=0x00FF88); await inter.response.send_message(embed=e,ephemeral=True)
@bot.tree.command(name="test-welcome",description="Test Welcome (Admin)")
async def test_welcome(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    await inter.response.send_message("⏳ Mengirim test welcome...",ephemeral=True); await on_member_join(inter.user)
@bot.tree.command(name="test-goodbye",description="Test Goodbye (Admin)")
async def test_goodbye(inter):
    if not inter.user.guild_permissions.administrator: await inter.response.send_message("Bukan admin!",ephemeral=True); return
    await inter.response.send_message("⏳ Mengirim test goodbye...",ephemeral=True); await on_member_remove(inter.user)
if __name__=="__main__": bot.run(TOKEN)
