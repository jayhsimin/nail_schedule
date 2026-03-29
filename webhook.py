from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
from config import LINE_CHANNEL_SECRET, LINE_CHANNEL_ACCESS_TOKEN
from llm import parse_message
from booking import *
import json

line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)

def handle_message(event: MessageEvent):
    user_id = event.source.user_id
    message_text = event.message.text

    # Get conversation state
    state = get_conversation_state(user_id)

    if state:
        # Handle ongoing conversation
        response = handle_ongoing_conversation(user_id, message_text, state)
    else:
        # Parse new message
        parsed = parse_message(message_text)
        response = handle_new_message(user_id, parsed)

    # Reply
    line_bot_api.reply_message(event.reply_token, TextSendMessage(text=response))

def handle_new_message(user_id: str, parsed: dict) -> str:
    try:
        intent = parsed.get('intent', 'query')
        datetime_str = parsed.get('datetime')
        missing = parsed.get('missing_fields', [])

        if intent == 'booking':
            if datetime_str and not missing:
                if create_booking(user_id, datetime_str):
                    clear_conversation_state(user_id)
                    return f"預約成功！時間：{datetime_str}"
                else:
                    return "該時段已被預約，請選擇其他時間。"
            elif missing:
                if 'time' in missing:
                    set_conversation_state(user_id, 'waiting_time', {'intent': 'booking', 'date': datetime_str})
                    return "請問幾點？(格式: HH:MM，例如 15:30)"
                elif 'date' in missing:
                    set_conversation_state(user_id, 'waiting_date', {'intent': 'booking'})
                    return "請問哪一天？(格式: MM/DD，例如 04/31)"
        elif intent == 'query':
            bookings = get_user_bookings(user_id)
            if bookings:
                msg = "您的預約：\n" + "\n".join([f"• {b['start_time']}" for b in bookings])
            else:
                msg = "您目前沒有任何預約。"
            return msg
        elif intent == 'cancel':
            if datetime_str:
                bookings = get_user_bookings(user_id)
                for b in bookings:
                    if b['start_time'].startswith(datetime_str[:10]):
                        cancel_booking(user_id, b['id'])
                        clear_conversation_state(user_id)
                        return "取消成功。"
                return "找不到該預約。"
            else:
                return "請指定要取消的預約日期。"
        elif intent == 'modify':
            bookings = get_user_bookings(user_id)
            if bookings:
                if datetime_str:
                    cancel_booking(user_id, bookings[0]['id'])
                    if create_booking(user_id, datetime_str):
                        clear_conversation_state(user_id)
                        return f"修改成功！新時間：{datetime_str}"
                    else:
                        return "新時段不可用。"
                else:
                    set_conversation_state(user_id, 'waiting_time', {'intent': 'modify', 'booking_id': bookings[0]['id']})
                    return "請問改成幾點？(格式: HH:MM)"
            else:
                return "您沒有預約可以修改。"
        return "我不明白您的意思。請說「我要預約明天三點」或「我有什麼預約？」"
    except Exception as e:
        print(f"處理訊息錯誤: {e}")
        return "系統處理中，請稍後再試。"

def handle_ongoing_conversation(user_id: str, message_text: str, state: dict) -> str:
    current_state = state['state']
    context = state['context']

    if current_state == 'waiting_time':
        # Assume time input, combine with date if available
        date = context.get('date')
        if date:
            datetime_str = f"{date}T{message_text}:00"  # Simple parse, assume HH:MM
            intent = context['intent']
            if intent == 'booking':
                if create_booking(user_id, datetime_str):
                    clear_conversation_state(user_id)
                    return f"預約成功！時間：{datetime_str}"
                else:
                    return "該時段已被預約。"
            elif intent == 'modify':
                booking_id = context['booking_id']
                cancel_booking(user_id, booking_id)
                if create_booking(user_id, datetime_str):
                    clear_conversation_state(user_id)
                    return f"修改成功！新時間：{datetime_str}"
                else:
                    return "新時段不可用。"
        else:
            return "請先提供日期。"
    elif current_state == 'waiting_date':
        # Handle date input
        # For simplicity, assume YYYY-MM-DD
        set_conversation_state(user_id, 'waiting_time', {'intent': 'booking', 'date': message_text})
        return "請問幾點？"
    return "對話狀態錯誤。"