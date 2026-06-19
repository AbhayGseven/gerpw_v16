# Copyright (c) 2025, gerpw and contributors
# For license information, please see license.txt

from frappe import _
import frappe
from frappe.model.document import Document
import requests
from gerpw_v16.gerpw_v16.custom.utils import message_auto_sender_send_message
from gerpw_v16.gerpw_v16.doctype.gerpw_logs.gerpw_logs import logging


class GerpwWhatsappUnofficial(Document):
	def after_insert(self):
		try:
			if self.type.strip() == "instant" and self.status.strip() == "pending":
				error, res = message_auto_sender_send_message(self.receiver, self.message, self.file_url, self.send_attachment)
				if res == None:
					update = frappe.get_doc("Gerpw Whatsapp Unofficial",self.name)
					update.error_message = error
					update.status = "error"
					update.save(ignore_permissions=True)
					frappe.db.commit()
					# frappe.msgprint(
					# 	msg="Error while sending whatsapp.",
					# 	title="Error",
					# )
					
				else:
					update = frappe.get_doc("Gerpw Whatsapp Unofficial",self.name)
					update.status = "completed"
					update.save(ignore_permissions=True)
					frappe.db.commit()
					# frappe.msgprint(
					# 	msg="Message sent on whatsapp successfully.",
					# 	title="Success",
					# )
	 
		except Exception as e:
			error_message = f"Error while sending message: {str(e)}"
			frappe.logger().error(error_message)
			update = frappe.get_doc("Gerpw Whatsapp Unofficial",self.name)
			update.error_message = error_message
			update.status = "error"
			update.save(ignore_permissions=True)
			frappe.db.commit()
			# frappe.msgprint(
			# 	msg="An error occurred while processing the whatsapp.",
			# 	title="Error",
			# )

@frappe.whitelist()
def send_whatsapp_unofficial(sender,receiver,message,file_url,sent_from,sent_by=frappe.session.user,status="pending",type="instant",send_attachment=1,to_be_sent_on=None):
	try:     
		doc = frappe.new_doc("Gerpw Whatsapp Unofficial")
		doc.sender = sender
		doc.receiver = receiver
		doc.message = message
		doc.file_url = file_url
		doc.sent_from = sent_from
		doc.sent_by = sent_by
		doc.status = status
		doc.type = type
		doc.send_attachment = send_attachment
		doc.to_be_sent_on = to_be_sent_on
		doc.channel_id = 5411
		doc.insert(ignore_permissions=True)

		if doc.name:
			return None, "Message sent successfully."
		else:	
			return "Error while sending whatsapp.", None

	except Exception as e:
		frappe.logger().error(f"Error while inserting gseven_whatsapp_unofficial: {str(e)}")
		return str(e), None		
	

@frappe.whitelist()
def send_whatsapp_unofficial_with_channel_id(sender,receiver,message,file_url,sent_from,sent_by,status,type,channel_id,send_attachment=1,to_be_sent_on=None):
	try:     
		doc = frappe.new_doc("Gerpw Whatsapp Unofficial")
		doc.sender = sender
		doc.receiver = receiver
		doc.message = message
		doc.file_url = file_url
		doc.sent_from = sent_from
		doc.sent_by = sent_by
		doc.status = status
		doc.type = type
		doc.send_attachment = send_attachment
		doc.to_be_sent_on = to_be_sent_on
		doc.channel_id = channel_id
		doc.insert(ignore_permissions=True)
		if doc.name:
			return None, "Message sent successfully."
		else:	
			return "Error while sending whatsapp.", None

	except Exception as e:
		frappe.logger().error(f"Error while inserting gseven_whatsapp_unofficial: {str(e)}")
		return str(e), None	
	

@frappe.whitelist(allow_guest=True)
def webhook():
	try:
		# Header authentication
		env = frappe.get_doc('Gerpw Setting')
		key = env.whatsapp_message_auto_sender_webhook
		provided_key = frappe.request.headers.get('X-Gseven-Webhook-Key')
		if not provided_key or provided_key != key:
			frappe.local.response.http_status_code = 401
			return {"status": "error", "message": _("Unauthorized access to webhook")}
		

		# Parse JSON body
		data = frappe.request.get_json(silent=True)
		if not data:
			frappe.local.response.http_status_code = 400
			return {"status": "error", "message": _("Invalid or empty JSON data in request body")}

		# Insert new Doc

		doc = frappe.new_doc("Gerpw Whatsapp Unofficial")
		doc.sender = data.get('senderNumber', "")
		doc.receiver = data.get('receiverNumber', "")

		internalPhone = frappe.get_single("Gerpw Setting").whatsapp_message_auto_sender_number

		if doc.sender == internalPhone:
			doc.sender = "me"

		if doc.receiver == internalPhone:
			doc.receiver = "me"



		doc.message = data.get('value', data.get('caption', ""))
		doc.sent_from = "whatsapp"
		doc.sent_by = "webhook"
		doc.json = data
		doc.type = 'instant'
		doc.status = 'completed'
		doc.file_url = data.get('filePath', "")
		doc.insert(ignore_permissions=True)


        #### get sender number and send system notification to executives
		sender_number = doc.sender
		
		if sender_number and sender_number != "me":
			if len(sender_number) >= 10:
				sender_number = sender_number[-10:] 

			crm_data = frappe.get_all('gseven crm lead',filters={'search_fields': ['like',f"%{sender_number}%"],'status':['in', 'pending,new']},fields=['name','contact_name','executive_one','executive_two'])

			if crm_data and len(crm_data) > 0:
				for crm in crm_data:
					executives = []
					if crm.executive_one:
						executives.append(crm.executive_one)
					if crm.executive_two and crm.executive_two != crm.executive_one:
						executives.append(crm.executive_two)
					for executive in executives:
						#sending the system notification
						notification = frappe.new_doc("Notification Log")
						notification.document_type = "gseven crm lead"
						notification.document_name = crm.name
						notification.subject = f"Whatsapp message received for lead {crm.contact_name}"
						notification.for_user = executive
						notification.from_user = "Administrator"
						notification.message = f"Whatsapp message received for lead {crm.contact_name}\nMessage: {doc.message}"
						notification.type = "Alert"
						notification.insert(ignore_permissions=True)

		frappe.db.commit()

		frappe.local.response.http_status_code = 200
		return {"status": "success", "message": _("Data saved successfully")}

	except Exception as e:
		frappe.local.response.http_status_code = 500
		frappe.logger().error(f"Error while inserting gseven_whatsapp_unofficial: {str(e)}")
		return {"status": "error", "message": str(e)}



def download_and_replace_file_urls():
	try:
		allowed_types = [
			"application/pdf",
			"image/",
			"application/vnd.ms-powerpoint",
			"application/vnd.openxmlformats-officedocument.presentationml.presentation"
		]
		
		records = frappe.get_all(
			"Gerpw Whatsapp Unofficial",
			filters={"file_url": ["like", "https://s3.wasabisys.com/%"]},
			fields=["name", "file_url"]
		)
		
		for record in records:
			url = record.file_url
			docname = record.name

			if not url:
				continue
			try:
				response = requests.get(url, stream=True)
				if response.status_code != 200:
					continue

				content_type = response.headers.get("Content-Type", "")

				if not any(content_type.startswith(t) for t in allowed_types):
					continue

				extension = ""
				if content_type.startswith("image/"):
					extension = content_type.split("/")[-1]
				elif content_type == "application/pdf":
					extension = "pdf"
				elif content_type == "application/vnd.ms-powerpoint":
					extension = "ppt"
				elif content_type == "application/vnd.openxmlformats-officedocument.presentationml.presentation":
					extension = "pptx"
				else:
					continue

				filename = f"{frappe.generate_hash(length=10)}.{extension}"
				
				file = frappe.get_doc({
					"doctype": "File",
					"file_name": filename,
					"content": response.content,
					"is_private": 1,
					"attached_to_doctype": "Gerpw Whatsapp Unofficial",
					"attached_to_name": docname
				})
				file.save(ignore_permissions=True)

				base_url_development = frappe.get_single("gseven settings").base_url_development
				base_url_production = frappe.get_single("gseven settings").base_url_production


				isProduction = frappe.get_single("gseven settings").is_production
				base_url = base_url_production if isProduction else base_url_development
				final_url = base_url.rstrip("/") + file.file_url
				frappe.db.set_value("Gerpw Whatsapp Unofficial", docname, "file_url", final_url)
				logging(f"file added", "info", "cronjob whatsapp download data", docname)


			except Exception as e:
				logging(f"Error processing file for {docname}: {str(e)}", "info", "cronjob whatsapp download data", docname)

		frappe.db.commit()

	except Exception as e:
		logging(f"Error in cron job download_and_replace_file_urls: {str(e)}",  "info", "cronjob whatsapp download data")
