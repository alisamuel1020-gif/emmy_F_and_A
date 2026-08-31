# Emma Agric & Fashion — Product Catalog Site

A Django-based e-commerce catalog site featuring two sections: **Agric** and **Fashion**. 
Products are managed entirely through Django's built-in admin panel—no coding required to add, edit, or hide items. 
Customers browse the catalog and tap "Enquire on WhatsApp" to place orders (there is no cart or online payment system).

---

## 📋 Table of Contents
1. [Pre-Deployment Configuration](#pre-deployment-configuration)
2. [Run Locally](#run-locally)
3. [Deploying to PythonAnywhere (Free)](#deploying-to-pythonanywhere-free)
4. [Managing Products](#managing-products)

---

## Pre-Deployment Configuration

Before running or deploying the site, you **must** edit the following files:

1. **WhatsApp Number**: 
   - Open `emmacatalog/settings.py`.
   - Find `WHATSAPP_NUMBER`.
   - Replace the placeholder with the real number in international format (digits only, no `+` or spaces).
   - Example: Nigerian number `080X XXX XXXX` becomes `2348XXXXXXXXX`.

2. **Site Name**:
   - Open `catalog/templates/catalog/base.html`.
   - Search for `Emma Agric & Fashion` and replace it with your desired site name.

---

## Run Locally

To preview the site on your local machine before deploying:

```bash
# 1. Navigate into the project directory
cd emmacatalog

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up the database
python manage.py migrate

# 5. Create your admin login (pick a real password)
python manage.py createsuperuser

# 6. Start the development server
python manage.py runserver