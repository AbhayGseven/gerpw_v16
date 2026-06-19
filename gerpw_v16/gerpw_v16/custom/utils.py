import frappe
from frappe.utils.data import now_datetime
import requests


def message_auto_sender_send_message(phone, text, file="", send_attachment=1):
	"""
	Sends a message using the Message Auto Sender API.

	Args:
		phone (str): The receiver's mobile phone number.
		text (str): The message text to be sent.
		file (str, optional): The file URL if an attachment is required. Defaults to an empty string.

	Returns:
		tuple: (bool, str, dict or None) - Returns error status, error message, and response body.
	"""
	env = frappe.get_doc('Gerpw Setting')

	if not env.enable_whatsapp_message_auto_sender:
		# frappe.logger().error(f"Please enable WhatsApp Message Auto Sender in settings.")
		return "Please enable WhatsApp Message Auto Sender in settings.", None

	url = "https://app.messageautosender.com/api/v1/message/create"

	query = {
		"api_key": env.whatsapp_message_auto_sender_api,
		"receiverMobileNo": phone,
		"channelId": env.whatsapp_message_auto_sender_channel_id,
		"message": text
	}
 
	if file and env.is_production and int(send_attachment) == 1:
		query["filePathUrl"] = f"{file}"

	try:
		resp = requests.get(url, params=query)
		if resp.status_code == 200:
			body = resp.json()
			return None, body  
		else:
			error_message = f"Failed to send message: {resp.status_code}, {resp.text}"
			frappe.logger().error(error_message)
			return error_message, None
	except requests.exceptions.RequestException as e:
		error_message = f"Error while sending message: {str(e)}"
		frappe.logger().error(error_message)
		return error_message, 

def red_lava(phone, text, file="", send_attachment=1):
	"""
	Sends a message using the redlava api.

	Args:
		phone (str): The receiver's mobile phone number.
		text (str): The message text to be sent.
		file (str, optional): The file URL if an attachment is required. Defaults to an empty string.

	Returns:
		tuple: (bool, str, dict or None) - Returns error status, error message, and response body.
	"""
	env = frappe.get_doc('Gerpw Setting')
	if not env.apikey: 
		return "Please add redlava whatsapp apiKey in gerp settings first", None

	if not env.phoneid:
		return "Please add WhatsApp redlava phoneId.", None
	if not env.x_phone_id:
		return "Please add WhatsApp redlava x-phone-id.", None

	url = "https://wa.redlava.in/api/v1/whatsapp/sendMessage"

	query = {
		"apiKey": env.apikey,
		
		"phoneId":env.phoneid
	}
	headers = {
		"x-phone-id":env.x_phone_id,
		"Content-Type": "application/json" 
	}
	body={
		"to":str(phone),
		"text":text
	}
	if file and env.is_production and int(send_attachment) == 1:
		query["filePathUrl"] = f"{file}"

	try:
		resp = requests.post(url, params=query, headers=headers, json=body)
		message_id = resp.json().get("waMessageId", "")
		if resp.status_code == 200:
			result = resp.json()
			return {"status": "success", "message": "Message sent successfully", "data": result, "message_id": message_id}
		else:
			error_message = f"Failed to send message: {resp.status_code}, {resp.text}"
			frappe.logger().error(error_message)
			return {"status": "error", "message": error_message}
	except Exception as e:
		error_message = f"Error while sending message: {str(e)}{frappe.get_traceback()}"
		frappe.logger().error(error_message)
		return {"status": "error", "message": error_message}

# sending schduled whatsapp
def auto_whatsapp_sender():
	try:

		data = frappe.db.get_all(
			'Gerpw Whatsapp Unofficial',
			filters={
				'status': 'pending',
				'type': 'schedule',
				'to_be_sent_on': ['<', now_datetime()]
			},
			fields=['*']
		)

		# this will send for all 
		# data = frappe.db.get_all(
		# 	'Gerpw Whatsapp Unofficial',
		# 	filters={
		# 		'status': 'pending',
		# 		'type': 'schedule',
		# 	},
		# 	fields=['*']
		# )

		
		for d in data:
			if d:
				try:
					error, res = message_auto_sender_send_message(d.get('receiver'), d.get('message'), d.get('file_url'), d.get('send_attachment'))
					if res == None:
						update = frappe.get_doc("Gerpw Whatsapp Unofficial", d.get('name'))
						update.error_message = error
						update.status = "error"
						update.save()
						frappe.db.commit()
						continue
					else:
						update = frappe.get_doc("Gerpw Whatsapp Unofficial", d.get('name'))
						update.status = "completed"
						update.save()
						frappe.db.commit()
						continue
				except Exception as e:
					frappe.logger().error(f"Error sending WhatsApp message: {str(e)}")
					update = frappe.get_doc("Gerpw Whatsapp Unofficial", d.get('name'))
					update.error_message = str(e)
					update.status = "error"
					update.save()
					frappe.db.commit()
					continue
	except Exception as e:
		frappe.logger().error(f"Error sending email: {str(e)}")
		return str(e), None

# method to get base url
# def get_base_url():
# 	env = frappe.get_doc('Gerpw Setting')
# 	if env.is_production:
# 		return env.base_url_production
# 	else:
# 		return env.base_url_development