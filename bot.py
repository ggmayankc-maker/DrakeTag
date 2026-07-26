import telebot
import threading
import time

from config import BOT_TOKEN , TAG_DELAY
from database import save_member, get_members

# -----------------------------------
# BOT START
# -----------------------------------

bot = telebot.TeleBot(
    BOT_TOKEN,
    parse_mode="Markdown",
    threaded=True
)

# Group Wise Tagging Status
running = {}


# -----------------------------------
# ADMIN CHECK
# -----------------------------------

def is_admin(chat_id, user_id):

    try:
        admins = bot.get_chat_administrators(chat_id)

        for admin in admins:
            if admin.user.id == user_id:
                return True

        return False

    except:
        return False


# -----------------------------------
# CANCEL FUNCTION
# -----------------------------------

def cancel(message):

    if not is_admin(
            message.chat.id,
            message.from_user.id):

        bot.send_message(
            message.chat.id,
            "Only Group Admins Can Use This Command."
        )
        return

    running[message.chat.id] = False

    bot.send_message(
        message.chat.id,
        "Tagging Cancelled Successfully."
    )


# -----------------------------------
# START TAGGING
# -----------------------------------

def start_tag(message):

    # ONLY GROUPS
    if message.chat.type not in [
            "group",
            "supergroup"
    ]:

        bot.send_message(
            message.chat.id,
            "This Command Works Only In Groups."
        )
        return

    # ADMIN CHECK
    if not is_admin(
            message.chat.id,
            message.from_user.id):

        bot.send_message(
            message.chat.id,
            "Only Group Admins Can Use This Command."
        )
        return

    # ALREADY RUNNING CHECK
    if running.get(message.chat.id):

        bot.send_message(
            message.chat.id,
            "Tagging Is Already Running."
        )
        return

    text = message.text.split(maxsplit=1)

    custom_message = ""

    if len(text) > 1:
        custom_message = text[1]

    thread = threading.Thread(
        target=tag_members,
        args=(
            message.chat.id,
            custom_message
        )
    )

    thread.start()


# -----------------------------------
# ONE BY ONE TAGGING
# -----------------------------------

def tag_members(chat_id, custom_message):

    running[chat_id] = True

    members = get_members(chat_id)

    try:
        bot.send_message(
            chat_id,
            f"Started Tagging {len(members)} Members."
        )
    except:
        pass

    for user_id, name in members:

        # CANCEL CHECK
        if not running.get(chat_id):
            break

        mention = (
            f"[{name}]"
            f"(tg://user?id={user_id})"
        )

        if custom_message:
            text = (
                f"{custom_message}\n\n"
                f"{mention}"
            )
        else:
            text = mention

        try:
            bot.send_message(
                chat_id,
                text,
                disable_web_page_preview=True
            )
        except:
            pass

        # FLOOD PROTECTION
        time.sleep(TAG_DELAY)

    running[chat_id] = False

    try:
        bot.send_message(
            chat_id,
            "Tagging Completed Successfully."
        )
    except:
        pass


# -----------------------------------
# COMMAND HANDLERS
# -----------------------------------

@bot.message_handler(commands=['alive'])
def alive_command(message):

    bot.send_message(
        message.chat.id,

        """
╔══════════════╗
   DRAKE TAG BOT
╚══════════════╝

Status : ONLINE
Tag System : ACTIVE
One By One Tagging : ACTIVE
Flood Protection : ENABLED

Bot Working Successfully.
"""
    )


@bot.message_handler(commands=['stats'])
def stats_command(message):

    members = get_members(message.chat.id)

    bot.send_message(
        message.chat.id,
        f"Saved Members : {len(members)}"
    )


@bot.message_handler(commands=['all', 'tagall'])
def tag_command(message):

    start_tag(message)


@bot.message_handler(commands=['cancel'])
def cancel_command(message):

    cancel(message)


# -----------------------------------
# SAVE USERS
# -----------------------------------

@bot.message_handler(func=lambda message: True)
def save_users(message):

    try:
        save_member(
            message.chat.id,
            message.from_user.id,
            message.from_user.first_name
        )
    except:
        pass


# -----------------------------------
# SAVE NEW MEMBERS
# -----------------------------------

@bot.message_handler(
    content_types=["new_chat_members"]
)
def save_new_members(message):

    for user in message.new_chat_members:

        try:
            save_member(
                message.chat.id,
                user.id,
                user.first_name
            )
        except:
            pass
        
@bot.message_handler(func=lambda message: True)
def test(message):

    print("----------------")
    print(message.chat.type)
    print(message.chat.id)
    print(message.text)
    print("----------------")


# -----------------------------------
# BOT START MESSAGE
# -----------------------------------

print("=" * 40)
print("DRAKE TAG BOT STARTED")
print(bot.get_me().username)
print("=" * 40)


# -----------------------------------
# START BOT
# -----------------------------------

bot.infinity_polling(
    skip_pending=True,
    
)

