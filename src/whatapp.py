# import requests
# import json

# # Replace with your credentials
# ACCESS_TOKEN = 'YOUR_ACCESS_TOKEN'
# PHONE_NUMBER_ID = '8125474054'
# RECIPIENT_PHONE = '80088983828'  # e.g., "15551234567"

# url = f"https://graph.facebook.com/v17.0/{PHONE_NUMBER_ID}/messages"

# headers = {
#     "Authorization": f"Bearer {ACCESS_TOKEN}",
#     "Content-Type": "application/json"
# }

# payload = {
#     "messaging_product": "whatsapp",
#     "to": RECIPIENT_PHONE,
#     "type": "text",
#     "text": {
#         "body": "Hello from Python via WhatsApp Cloud API!"
#     }
# }

# response = requests.post(url, headers=headers, json=payload)

# print(response.status_code)
# print(response.json())
import pywhatkit

pywhatkit.sendwhatmsg("+918125474054", "Hello from pywhatkit!", 22, 48)  # Sends at 5:30 PM
