# Guía de integración — Repuestos Chino Reyes

## Rutas e interfaces
| Ruta | Pantalla |
|---|---|
| / | Inicio comercial |
| /catalog | Catálogo, categorías y búsqueda |
| /product/:id | Ficha, carrusel, compatibilidad |
| /cart | Carrito |
| /login, /register, /recover | Acceso, registro y recuperación informativa |
| /checkout | Datos de entrega y solicitud |
| /order/:id | Resumen, QR, comprobante, seguimiento según estado |
| /account | Cuenta e historial |
| /contact, /policies | Contacto y políticas pendientes |
| /admin | Acceso privado y dashboard |
| /admin/products | Guía de repuestos, búsqueda y disponibilidad |
| /admin/new, /admin/edit/:id | Registro y edición, fotos, precios, ubicación |
| /admin/categories, /admin/locations | Configuración dinámica |
| /admin/orders, /admin/order/:id | Pedidos, cotizaciones, comprobantes, estados |
| /admin/sales | Registro e historial de ventas físicas |
| /admin/customers | Clientes |
| /admin/settings, /admin/profile | Configuración y perfil |
| Otras | Página no encontrada |

## API propuesta (no implementada)
GET /api/products?query=&category= — solo DTO público (id, nombre, categoría, marca, compatibilidad, código, descripción, fotos, precio venta/promoción, disponibilidad). No enviar costo ni ubicación.
GET /api/categories — categorías activas.
POST /api/auth/register, /login, /logout; GET /api/me; recuperación con medio verificado (decidir método).
GET /api/admin/products; POST /api/admin/products; PATCH /api/admin/products/:id — autorizados por servidor. Validar precio > 0, costo >= 0, promoción inferior a venta y código único.
POST /api/admin/products/:id/photos — máximo 10, imágenes reales verificadas, almacenamiento de objetos, orden y portada. Permitir borrar y reordenar.
CRUD /api/admin/categories y /api/admin/locations — impedir eliminación de registros referenciados; cambios de nombre consistentes.
POST /api/orders — cliente autenticado; servidor obtiene precio y disponibilidad, calcula subtotal, guarda instantánea de precios y entrega; no confiar en valores del navegador.
GET /api/orders/:id — solo propietario o administrador; no devolver costos al cliente.
POST /api/orders/:id/proof — comprobante privado, validación de tipo/tamaño, estado en verificación.
PATCH /api/admin/orders/:id/quote — tarifa de envío antes de pago.
PATCH /api/admin/orders/:id/status — validar transición, registrar actor, fecha, motivo; confirmar abono tras comprobar movimiento real y evitar reutilización.
POST /api/admin/sales — registrar venta física, cantidad vendida como dato transaccional (no stock), permitir marcar agotado. Mantener registro de ambas modalidades.
GET/PATCH /api/admin/settings — configurar QR, titular, tarifas, dirección. Publicar QR y titular únicamente por el endpoint autorizado de pago.

## Modelo relacional sugerido
users(id, username único, phone nullable, password_hash, role, created_at); categories; locations(zone, shelf, level); products(category_id, location_id, code único, nombre, marca, compatibilidad, costo, venta, promoción, disponible); product_photos(product_id, storage_key, sort_order); orders(user_id nullable para venta física, channel, status, subtotal, shipping nullable, delivery, contact, address, created_at); order_items(order_id, product_id, name_snapshot, qty, unit_price, cost_snapshot); payment_proofs(order_id, storage_key, status, reviewed_by); settings; audit_log. Usar DECIMAL/NUMERIC para dinero y restricciones de integridad. No almacenar contraseñas en texto plano ni usar SHA-256 simple en producción: usar Argon2id/bcrypt y sesiones seguras.

## Estados
Por cotizar → Pendiente de pago → En verificación → Pago confirmado → En preparación → Enviado → Entregado. Rechazo vuelve a Pendiente de pago. Cancelación previa a abono; para cancelaciones posteriores implementar reembolso y auditoría. Venta física: Venta registrada. Si el producto se agota tras solicitar pedido, revisar disponibilidad antes de confirmar abono; como no hay cantidades ni reservas, sigue existiendo riesgo de sobreventa. Se recomienda validar disponibilidad antes de habilitar QR en producción.

## Antes de publicar
Backend con autorización y validación, persistencia multiusuario, HTTPS/dominio, almacenamiento privado de comprobantes, imágenes optimizadas, recuperación de cuenta, políticas de protección de datos y ventas, QR verificado por el comercio, tarifas y cobertura real, pruebas en dispositivos, copias de seguridad, límites de archivos y peticiones, accesibilidad y auditoría. No publicar credenciales demo. Confirmar dirección completa, teléfono, condiciones de devolución, comprobantes fiscales y modalidad logística. Si se migra a React, conservar tokens visuales, SVG, estilos responsive y flujos; separar páginas, layouts, componentes y servicios sin alterar contratos.
