
Viajes Aventura - Sistema de Gestión Turística

Sistema de software desarrollado en Python aplicando Programación Orientada a Objetos Seguro (POOS) y una arquitectura en 4 capas, diseñado para centralizar y automatizar la gestión de destinos turísticos, armado de paquetes combinados, reservas con control de cupos en tiempo real y simulación de pagos para la agencia Viajes Aventura.

1. Arquitectura del Proyecto (4 Capas)

El código fuente sigue la convención técnica en inglés (src/) con mensajes de interfaz en español, separando estrictamente las responsabilidades:
• Capa de Presentación (src/menus/ y src/main.py): Controla la navegación en consola diferenciada por roles (auth_menu.py, admin_menu.py, client_menu.py) y delega el saneamiento y límite de longitud de entradas a inputs.py.
• Capa de Servicios (src/services/): Orquesta las reglas de negocio (auth_service.py, destination_service.py, package_service.py, booking_service.py) y exige validación de sesión y privilegios (permissions.py).
• Capa de Dominio (src/domain/): Contiene las entidades puras (Person, Client, Admin, User, Destination, TravelPackage, Booking, Payment), implementando herencia, polimorfismo y encapsulamiento.
• Capa de Persistencia (src/persistence/): Implementa el patrón DAO (PersonDAO, UserDAO, DestinationDAO, PackageDAO, BookingDAO, PaymentDAO) con consultas parametrizadas y soporte dual automático para SQLite y MySQL (connection.py).

2. Seguridad y Calidad Implementada

• Cifrado de Credenciales: Las contraseñas se almacenan mediante hash criptográfico con salt utilizando la librería oficial bcrypt (con respaldo en hashlib.sha256).
• Control de Acceso Basado en Roles (RBAC): Validación estricta en servicios mediante require_session() y require_admin() para bloquear operaciones no autorizadas.
• Validación de Entradas: Control de tipos, rangos numéricos y longitud máxima de caracteres (MAX_LEN) sincronizado con los campos VARCHAR de la base de datos.
• Integridad Histórica y Transaccional: Uso de retiro lógico (active = 0) en destinos asociados a paquetes y transacciones atómicas (commit / rollback) en reservas y pagos.

3. Requisitos e Instalación en Entorno Limpio

1. Clonar el repositorio y entrar a la carpeta raíz:bash
git clone https://github.com/raynor1294/Proyecto_viaje_aventura.git
cd Proyecto_viaje_aventura
Usa el código con precaución.
2. Crear y activar el entorno virtual (.venv):
	Windows (PowerShell):powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
Usa el código con precaución.
	Windows (Git Bash):bash
python -m venv .venv
source .venv/Scripts/activate
Usa el código con precaución.
3. Instalar las dependencias oficiales:bash
pip install -r requirements.txt
Usa el código con precaución.
4. Configurar las variables de entorno (.env):
Copie el archivo .env.example y renómbrelo a .env en la raíz del proyecto:
	Para ejecutar con SQLite (por defecto, sin servidor externo):env
DB_ENGINE=sqlite
DB_PATH=viajes_aventura.db
Usa el código con precaución.
	Para ejecutar con MySQL (requiere servidor activo y base de datos viajes_aventura creada):env
DB_ENGINE=mysql
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=viajes_aventura
Usa el código con precaución.

4. Ejecución y Credenciales de Prueba

Ejecute el orquestador principal desde la raíz del proyecto:
bash
python src/main.py
Usa el código con precaución.
Al iniciar por primera vez, el sistema crea automáticamente las tablas en el motor configurado e inyecta una cuenta semilla de administrador:
• Usuario: admin
• Contraseña: admin1234