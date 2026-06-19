# Copyright (c) 2025, gerpw and contributors
# For license information, please see license.txt

import random
import frappe
from frappe.model.document import Document


class GerpwLogs(Document):
	pass


@frappe.whitelist(allow_guest=True)
def logging(data="", level="error", type="", process_id=""):

	obj = {
		"data": data, # the error string 
		"level": level, # error or info 
		"type": type,   # function name or identifier where the error sis comming from 
		"process_id": process_id, # random number or a personalized id for the process
		"datetime": frappe.utils.now() # current date and time 
	}

	if obj.get("process_id") == "":
		obj["process_id"] = str(random.randint(1000, 9999))


	log = frappe.new_doc("gerp log")
	log.type = obj.get("type")
	log.datetime = obj.get("datetime")
	log.level = obj.get("level")
	log.data = obj.get("data")
	log.process_id = obj.get("process_id")
	log.insert(ignore_permissions=True)
	frappe.db.commit()

