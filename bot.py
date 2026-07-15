import discord
from discord.ext import commands
from dotenv import load_dotenv
import re
import os

# ── Load environment variables from .env ──
load_dotenv()

BOT_TOKEN      = os.getenv("BOT_TOKEN")
WARN_MESSAGE   = os.getenv("WARN_MESSAGE", "🚫 {user}, you do not have a required permissions!")
ENABLE_LOG     = os.getenv("ENABLE_LOG", "false").lower() == "true"
LOG_CHANNEL_ID = int(os.getenv("LOG_CHANNEL_ID", "0"))

# Parse comma-separated role IDs into a list of integers
ALLOWED_ROLES: list[int] = [
    int(rid.strip())
    for rid in os.getenv("ALLOWED_ROLE_IDS", "").split(",")
    if rid.strip().isdigit()
]

# ── Validate required config ──
if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN is missing from your .env file!")

# ── URL detection pattern ──
URL_PATTERN = re.compile(
    r"(https?://[^\s]+|www\.[^\s]+|\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?)",
    re.IGNORECASE
)

# ── Bot setup ──
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


def has_allowed_role(member: discord.Member) -> bool:
    """Return True if the member has at least one allowed role."""
    member_role_ids = {role.id for role in member.roles}
    return bool(member_role_ids & set(ALLOWED_ROLES))


@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user} (ID: {bot.user.id})")
    print(f"🔒 Link filter active")
    print(f"🎭 Allowed role IDs: {ALLOWED_ROLES if ALLOWED_ROLES else 'None set'}")
    print(f"📋 Logging enabled: {ENABLE_LOG}")


@bot.event
async def on_message(message: discord.Message):
    # Ignore bots
    if message.author.bot:
        return

    # Process commands first
    await bot.process_commands(message)

    # Check if message contains a URL
    if not URL_PATTERN.search(message.content):
        return

    # Allow if user has a permitted role
    if has_allowed_role(message.author):
        return

    # ── Delete the message ──
    try:
        await message.delete()
    except discord.Forbidden:
        print(f"⚠️  No permission to delete in #{message.channel.name}")
        return
    except discord.NotFound:
        return

    # ── Warn the user ──
    warn = WARN_MESSAGE.format(user=message.author.mention)
    try:
        warning_msg = await message.channel.send(warn)
        await warning_msg.delete(delay=5)
    except discord.Forbidden:
        pass

    # ── Log to mod channel ──
    if ENABLE_LOG and LOG_CHANNEL_ID:
        log_channel = bot.get_channel(LOG_CHANNEL_ID)
        if log_channel:
            embed = discord.Embed(title="🔗 Link Blocked", color=discord.Color.red())
            embed.add_field(name="User",    value=f"{message.author} ({message.author.id})", inline=False)
            embed.add_field(name="Channel", value=message.channel.mention, inline=False)
            embed.add_field(name="Content", value=message.content[:1000], inline=False)
            try:
                await log_channel.send(embed=embed)
            except discord.Forbidden:
                pass


# ─────────────────────────────────────────
#  ADMIN COMMANDS
# ─────────────────────────────────────────

@bot.command(name="allowrole")
@commands.has_permissions(administrator=True)
async def allow_role(ctx, role_id: int):
    """Add a role ID to the allowed list. Usage: !allowrole 123456789"""
    if role_id not in ALLOWED_ROLES:
        ALLOWED_ROLES.append(role_id)
        await ctx.send(f"✅ Role `{role_id}` can now post links.")
    else:
        await ctx.send(f"ℹ️ Role `{role_id}` is already allowed.")


@bot.command(name="removerole")
@commands.has_permissions(administrator=True)
async def remove_role(ctx, role_id: int):
    """Remove a role ID from the allowed list. Usage: !removerole 123456789"""
    if role_id in ALLOWED_ROLES:
        ALLOWED_ROLES.remove(role_id)
        await ctx.send(f"✅ Role `{role_id}` can no longer post links.")
    else:
        await ctx.send(f"⚠️ Role `{role_id}` was not in the allowed list.")


@bot.command(name="listroles")
@commands.has_permissions(administrator=True)
async def list_roles(ctx):
    """Show all role IDs currently allowed to post links."""
    roles = ", ".join(f"`{r}`" for r in ALLOWED_ROLES) if ALLOWED_ROLES else "None"
    await ctx.send(f"🔓 Allowed role IDs: {roles}")


# ─────────────────────────────────────────
bot.run(BOT_TOKEN)
