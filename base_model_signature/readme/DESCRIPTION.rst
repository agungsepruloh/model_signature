Give any Odoo model a reusable signature field. Base Module Signature ships the model.signature mixin that the company, employee and user signature modules build on, so custom records can capture and store signatures by inheriting one shared model.

Key Features
^^^^^^^^^^^^

- Add a Signature field to any model with a single mixin
- Store a signature image on every record that inherits the model
- Reuse one field definition across companies, employees and users
- Share one technical model between all signature modules
- Extend your own custom models without rewriting signature storage

Notes
^^^^^

- Technical base module: it adds no menu or view on its own
- Install a module that inherits the mixin to show the field

Screenshots
^^^^^^^^^^^

1. Company form — shared Signature field inherited by the company model

   .. image:: static/description/screenshots/screenshot_1.png
      :alt: Company form
      :width: 100%

2. Employee form — the same Signature field on an HR record

   .. image:: static/description/screenshots/screenshot_2.png
      :alt: Employee form
      :width: 100%

3. User form — one mixin, signatures on user profiles

   .. image:: static/description/screenshots/screenshot_3.png
      :alt: User form
      :width: 100%
