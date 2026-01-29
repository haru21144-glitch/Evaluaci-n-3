Requisitos
Python 3.8+
pip
Instalación rápida
Crear y activar un entorno virtual:

python -m venv venv
.\venv\Scripts\Activate.ps1
Instalar dependencias:

pip install -r requirements.txt
Migraciones y usuario administrador:

python manage.py migrate
python manage.py createsuperuser
Ejecutar el servidor de desarrollo:

python manage.py runserver
