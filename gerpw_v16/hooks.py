app_name = "gerpw_v16"
app_title = "Gerpw V16"
app_publisher = "Gseven Computer Business"
app_description = "This share the messages on whatsapp"
app_email = "gokul@gseven.in"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "gerpw_v16",
# 		"logo": "/assets/gerpw_v16/logo.png",
# 		"title": "Gerpw V16",
# 		"route": "/gerpw_v16",
# 		"has_permission": "gerpw_v16.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/gerpw_v16/css/gerpw_v16.css"
# app_include_js = "/assets/gerpw_v16/js/gerpw_v16.js"

# include js, css files in header of web template
# web_include_css = "/assets/gerpw_v16/css/gerpw_v16.css"
# web_include_js = "/assets/gerpw_v16/js/gerpw_v16.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "gerpw_v16/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "gerpw_v16/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "gerpw_v16.utils.jinja_methods",
# 	"filters": "gerpw_v16.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "gerpw_v16.install.before_install"
# after_install = "gerpw_v16.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "gerpw_v16.uninstall.before_uninstall"
# after_uninstall = "gerpw_v16.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "gerpw_v16.utils.before_app_install"
# after_app_install = "gerpw_v16.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "gerpw_v16.utils.before_app_uninstall"
# after_app_uninstall = "gerpw_v16.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "gerpw_v16.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "gerpw_v16.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

scheduler_events = {
    "Cron": {
        "* * * * *": [
            "gerpw_v16.gerpw_v16.custom.utils.auto_whatsapp_sender"
        ]
    }
    

# scheduler_events = {
# 	"all": [
# 		"gerpw_v16.tasks.all"
# 	],
# 	"daily": [
# 		"gerpw_v16.tasks.daily"
# 	],
# 	"hourly": [
# 		"gerpw_v16.tasks.hourly"
# 	],
# 	"weekly": [
# 		"gerpw_v16.tasks.weekly"
# 	],
# 	"monthly": [
# 		"gerpw_v16.tasks.monthly"
# 	],
}

# Testing
# -------

# before_tests = "gerpw_v16.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "gerpw_v16.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "gerpw_v16.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "gerpw_v16.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["gerpw_v16.utils.before_request"]
# after_request = ["gerpw_v16.utils.after_request"]

# Job Events
# ----------
# before_job = ["gerpw_v16.utils.before_job"]
# after_job = ["gerpw_v16.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"gerpw_v16.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

