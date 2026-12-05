# Frontend V0.2.0-alpha.1
Primer incremento: tienda pública responsive, catálogo, filtros, detalle, favoritos, carrito y tema claro/oscuro. Datos de ejemplo en `src/model.ts`, ilustraciones reutilizadas del prototipo. Estado de sesión en memoria; no hay autenticación, pedidos, pagos, persistencia ni administración React todavía. No publicar como tienda operativa. Logo tipográfico provisional. PWA pendiente. Los precios, compatibilidades y categorías son ficticios.

Requiere Node.js 22 LTS. Desde frontend: `npm install`, `npm run dev`, `npm run build`. Abrir la URL que Vite indique. No se ha generado lockfile ni ejecutado compilación porque este entorno no accede al registro npm. Generar y versionar package-lock.json después de instalar. Revisar navegación, foco de diálogos y tamaños reales antes de aprobar.

Integración: copiar solo la carpeta frontend a la raíz del repositorio, conservar prototype y docs. No subir node_modules ni dist. Próximo incremento: cuenta cliente, solicitud de pedido y panel administrativo con servicios de datos desacoplados; después API FastAPI y PostgreSQL. Nunca incorporar costos, ubicaciones privadas, credenciales o datos reales en el bundle público.
