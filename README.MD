1. Requerimientos Funcionales (RF)
Autenticación y Usuarios

RF-01 (Registro y Login): El sistema debe permitir registrar usuarios con correo único y contraseña (almacenada con hash bcrypt), e iniciar sesión devolviendo un Access Token (JWT) y un Refresh Token.

RF-02 (Roles / RBAC): Deben existir al menos dos roles: admin (gestiona catálogo, stock y aprueba/cancela reservas) y user (consulta recursos y gestiona solo sus propias reservas).

RF-03 (Perfil y sesión): El usuario debe poder consultar su perfil (/me), renovar su token (/refresh) y cerrar sesión invalidando el token actual (control por token version o lista de revocación).

Inventario / Recursos

RF-04 (Gestión de categorías y recursos): El admin puede crear, editar, listar y desactivar (soft delete) categorías y recursos/equipos con nombre, descripción, cantidad total, stock disponible y estado (activo, mantenimiento, inactivo).

RF-05 (Consulta con filtros y paginación): Cualquier usuario autenticado puede listar recursos con paginación (page, limit), búsqueda por texto y filtro por categoría o disponibilidad.

RF-06 (Movimientos de stock): Todo cambio manual de stock (entradas, bajas por daño, ajustes) debe quedar registrado en un historial con usuario, fecha, cantidad y motivo.

Reservas

RF-07 (Crear reserva): Un usuario puede reservar una cantidad de uno o varios recursos especificando fecha_inicio y fecha_fin. El sistema debe validar que las fechas sean coherentes y que exista un stock suficiente.

RF-08 (Ciclo de vida de la reserva): Las reservas deben pasar por estados controlados: pendiente → confirmada → completada o cancelada. Al cancelar o completar, el stock comprometido se libera automáticamente.

RF-09 (Mis reservas vs. todas): Un user solo puede ver y cancelar sus propias reservas; un admin puede ver, filtrar por estado/fecha y gestionar todas.

2. Requerimientos No Funcionales (RNF)
RNF-01 (Concurrencia e integridad): Al crear o cancelar una reserva, el sistema debe usar transacciones de base de datos con bloqueo pesimista (SELECT ... FOR UPDATE) para evitar race conditions (dos usuarios reservando la última unidad al mismo tiempo y dejando stock negativo).

RNF-02 (Seguridad):

Rate limiting en el endpoint de login para frenar ataques de fuerza bruta.

Validación estricta de datos de entrada con Pydantic.

Configuración sensible (claves JWT, credenciales de BD) únicamente mediante variables de entorno (.env, con su respectivo .env.example).

RNF-03 (Rendimiento SQL): Índices en llaves foráneas, email de usuarios, campos de búsqueda de recursos y columnas de fechas/estado en reservas para evitar escaneos completos y consultas N+1.

RNF-04 (Pruebas automatizadas): Pruebas unitarias y de integración con pytest cubriendo autenticación, RBAC (que un user no acceda a rutas de admin), validación de stock y manejo de errores.

RNF-05 (Documentación y contenedorización): Documentación automática con Swagger/OpenAPI (/docs) y un Dockerfile + docker-compose.yml para levantar la API y MySQL en un solo comando.

3. Reglas de Negocio Clave
No se puede eliminar físicamente un recurso que tenga reservas históricas (solo desactivarlo).

Un usuario no puede crear una reserva con fecha_inicio en el pasado ni con fecha_fin anterior a fecha_inicio.

Solo se pueden cancelar reservas en estado pendiente o confirmada.

El stock disponible nunca puede ser menor que 0 ni mayor que el stock total.

4. Estructura mínima de entidades (Base de Datos)
Para empezar limpio, te bastan 5 tablas principales:

users: id, name, email, password_hash, role, token_version, is_active, created_at

categories: id, name, description

resources: id, category_id, name, description, total_stock, available_stock, status, created_at

stock_movements: id, resource_id, user_id, type (in/out/adjustment), quantity, reason, created_at

reservations: id, user_id, resource_id, quantity, start_date, end_date, status, created_at