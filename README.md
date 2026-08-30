# Emma Agric & Fashion — product catalog site

A Django site with two sections (Agric, Fashion). Products are managed
through Django's built-in admin panel — no coding needed to add, edit,
or hide a product. Customers browse and tap "Enquire on WhatsApp" to order;
there is no cart or payment on the site itself.

## Before you do anything: two things to edit

1. **WhatsApp number** — open `emmacatalog/settings.py`, find `WHATSAPP_NUMBER`,
   and replace the placeholder with the real number in international format
   (digits only, no `+`, no spaces). Example: a Nigerian number
   `080X XXX XXXX` becomes `2348XXXXXXXXX`.
2. **Site name** — it currently says "Emma Agric & Fashion" in
   `catalog/templates/catalog/base.html`. Change it there if the name
   should be different.

## 1. Run it locally first (to preview before deploying)

```
cd emmacatalog
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # creates YOUR admin login — pick a real password
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/admin/`
to log in and add a product (photo, name, price, category, description).
That product should now appear on the site.

## 2. Deploying to PythonAnywhere (free)

1. Create a free account at pythonanywhere.com.
2. **Upload the code**: on the "Files" tab, upload this whole folder as a
   zip, then open a **Bash console** (from the "Consoles" tab) and run
   `unzip emmacatalog.zip` to extract it.
3. In that Bash console, create a virtual environment and install
   dependencies:
   ```
   mkvirtualenv --python=python3.12 emmacatalog-env
   pip install -r requirements.txt
   ```
4. Go to the **Web** tab → **Add a new web app** → choose
   **Manual configuration** → **Python 3.12**.
5. On that same Web tab, set:
   - **Virtualenv**: the path to the `emmacatalog-env` you just made
     (e.g. `/home/yourusername/.virtualenvs/emmacatalog-env`)
   - **Source code / Working directory**: the path to this project folder
6. Click the **WSGI configuration file** link on the Web tab and replace
   its contents with:
   ```python
   import sys, os
   path = '/home/yourusername/emmacatalog'   # <- your actual path
   if path not in sys.path:
       sys.path.insert(0, path)
   os.environ['DJANGO_SETTINGS_MODULE'] = 'emmacatalog.settings'
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
7. Back in the Bash console, run:
   ```
   python manage.py collectstatic
   python manage.py migrate
   python manage.py createsuperuser
   ```
8. On the Web tab, scroll to **Static files** and add two mappings:
   - URL `/static/` → path to `.../emmacatalog/staticfiles`
   - URL `/media/` → path to `.../emmacatalog/media`
9. In `emmacatalog/settings.py`, set:
   - `DEBUG = False`
   - `ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']`
10. Click the big green **Reload** button on the Web tab. Your site is live
    at `yourusername.pythonanywhere.com`.

**One recurring task**: PythonAnywhere's free web app expires roughly every
month unless renewed. There's a reminder/renew option on the Web tab —
check it periodically, or the site will go offline until you do.

## Day-to-day: how Emmanuel manages products

1. Go to `yourusername.pythonanywhere.com/admin/` and log in.
2. Click **Products** → **Add product**: upload a photo, set name, price,
   category (Agric or Fashion), and a short description → **Save**.
3. To take something down without deleting it, open the product and
   untick **Is available** — or tick/untick it right from the product
   list without opening each one.
