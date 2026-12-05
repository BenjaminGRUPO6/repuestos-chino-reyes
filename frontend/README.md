# Repuestos Chino Reyes — Alpha 2
Confianza en cada repuesto. Demo local, sin pagos reales, sin backend.

Node 22.13+ recomendado (pruebas con eliminación de tipos). Conservar package-lock.json del repositorio; `npm install` actualiza la versión raíz sin agregar dependencias.

```powershell
npm.cmd install
npm.cmd test
npm.cmd run build
npm.cmd run dev
```

Probar en localhost: seleccionar un producto disponible, abrir carrito, solicitar compra, registrar usuario ficticio (mínimo 8 caracteres de contraseña), indicar entrega y celular ficticio de 9 dígitos. El pedido queda pendiente de confirmación. Abrir simulador explícito de administrador, confirmar disponibilidad (tarifa de prueba si delivery), elegir método y subir imagen ficticia JPG/PNG/WebP hasta 500 KB con número de operación ficticio. Verificar que el estado quede en revisión; simular verificación, envío y entrega. Cerrar y abrir sesión, recargar para revisar persistencia. Probar en modo claro/oscuro y en pantalla móvil. El carrito, preferencias y datos de demostración son locales al navegador; favoritos y carrito son del dispositivo, no de una cuenta. Los comprobantes consumen espacio de almacenamiento local limitado. No usar datos personales ni contraseñas reales. Recuperación de contraseña solo muestra el aviso de backend pendiente. No existe QR ni datos bancarios reales. El simulador no tiene permisos de administrador reales y no debe publicarse. La ventana lateral cierra con Escape; falta validar gestión de foco. Las rutas de cuenta y pedidos se implementan como paneles; React Router queda pendiente. El backend debe validar toda la información y sustituir la persistencia local. Las reglas de negocio de compra se prueban con npm test; compilación integral y prueba visual deben realizarse en el equipo de desarrollo.

## Alpha 3 — Administración local
Actualización sobre Alpha 2. Ejecuta `npm.cmd install`, `npm.cmd test` (15 pruebas), `npm.cmd run build`, `npm.cmd run dev`. Abre `http://localhost:5173/#/admin` (o el puerto indicado por Vite). Contraseña demo: `Demo1234`. No es seguridad real; no uses datos reales. Conserva los datos locales Alpha 2 y el lockfile existente, que npm actualizará. El catálogo administrativo tiene su propia clave local. Productos iniciales, costos cero y ubicación son ficticios. Prueba alta de categoría, ubicación y proveedor; registro en borrador, publicación, edición, agotado y archivado. Prueba hasta diez imágenes (JPEG, PNG, WebP; se reducen a JPEG de hasta 900 px); cámara depende del navegador y dispositivo. La publicación exige foto, ubicación y compatibilidad. Verifica la tienda, la galería y los pedidos antes y después de editar. El simulador de pedidos se trasladó a administración: confirma físicamente cantidades antes de habilitar pago; usa solamente comprobantes ficticios. La persistencia es local, con cuota limitada, no sincroniza dispositivos. Promociones se evalúan al renderizar. No hay 2FA real, API, ventas físicas, reportes ni gestión completa de envíos todavía. La compilación integral y pruebas visuales requieren el entorno local con dependencias instaladas.

## Alpha 4 — Gestión comercial
Actualización incremental sobre Alpha 3 (commit c041191). Mantener imágenes, index.html, vite.config.ts, tsconfig.json y lockfile existentes; npm install sincroniza versión del lockfile. Copiar también .github/workflows/frontend.yml desde el ZIP al directorio raíz del repositorio. No sustituir el workflow del prototipo.
- Administración demo: ventas físicas de un repuesto por registro, cantidad, precio, forma de pago y cliente opcional. Confirmar disponibilidad real después de cada venta; no hay stock numérico.
- Pedidos: al verificar un comprobante simulado se registra una venta virtual con costo vigente en ese momento, no el costo futuro. Pedidos ya pagados en Alpha 3 no se imputan retroactivamente porque no hay registro histórico confiable. Los costos de semillas son ficticios. Las escrituras locales de pedido y venta no son una transacción atómica; producción requiere backend.
- Reportes por día, semana (lunes), mes, todos; canal; ingresos, costo, ganancia bruta de productos y delivery separado. CSV con separador punto y coma y BOM UTF-8, compatible con importación Excel; XLSX nativo pendiente. No es una utilidad neta ni reporte tributario.
- Configuración: banner (texto y visibilidad), dirección, horario, WhatsApp y métodos de pago demo. QR, datos bancarios, tarifas reales y enlaces de redes sociales siguen pendientes. Los links WhatsApp abren el servicio externo; no envían mensajes automáticamente.
- Estados de pedido: pago verificado, preparación, listo para recojo o enviado, entregado. Envío nacional requiere seguimiento. Duplicidad de operación verificada bloqueada por método.
- Persistencia local compartida dentro del mismo origen y navegador, no sincronización entre equipos o pestañas en tiempo real. No introducir datos reales; autenticación simulada, sin 2FA ni seguridad de producción.
- Validación: npm test (22 casos), npm run build, npm run dev. Comprobar venta física con cantidad 2 y precio 40 costo 25 (ingreso 80, ganancia bruta 30), venta virtual al confirmar abono, no duplicación al recargar, estados de entrega, cambio banner y métodos, exportación CSV. La compilación completa no se pudo ejecutar en el entorno de entrega por dependencias NPM ausentes; GitHub Actions y equipo local deberán confirmarla.

## Beta 1 — Experiencia de usuario y PWA inicial
Base: Alpha 4, commit `5acdaa4163877f9b5b68c59639872bf67b01c6d3`. Aplicar solo los archivos de este ZIP, manteniendo package-lock.json y los datos locales existentes. No restaurar el archivo antiguo Business.tsx: la interfaz comercial se llama BusinessPanel.tsx en Alpha 4 corregido. No hay dependencias nuevas.

- Marca CR provisional en SVG, favicon e iconos PWA, sin aprobación del logotipo oficial.
- Navegación comercial (anclas y paneles existentes), buscador que ignora tildes y admite varias palabras, filtro disponible, orden por precio efectivo/nombre.
- Galería de miniaturas, botones anterior/siguiente, carga diferida de imágenes, mejoras CSS en tienda/administración y soporte de movimiento reducido.
- Gestión inicial del foco y tabulación en paneles laterales, Escape conservado; prueba con teclado y lector de pantalla pendiente.
- Manifest PWA y service worker en compilación de producción, para localhost/HTTPS; cuando no hay red se muestra una página de aviso. No se almacenan respuestas de API ni datos privados en Cache Storage. No permite comprar ni administrar sin conexión; prueba de instalación en navegador real pendiente.
- GitHub Actions ejecutará pruebas y compilación en Ubuntu y Windows. 26 casos unitarios de lógica. No hay pruebas E2E automatizadas aún.
- React Router, XLSX nativo, modularización completa, logotipo aprobado, pruebas de navegador, API, autenticación real/2FA y alojamiento comercial pendientes. No publicar esta demo con información real.

Validar con `npm.cmd install --package-lock-only --ignore-scripts`, `npm.cmd ci` si faltan dependencias, `npm.cmd test`, `npm.cmd run build`, `npm.cmd run preview`. Revisar toda la regresión Alpha 1–4 y los nuevos filtros, galería, navegación por teclado, modo oscuro, móvil y manifest. Probar PWA en preview, no en dev. La compilación integral no se pudo completar en el entorno de generación porque no están instaladas las dependencias.

## 0.2.0-beta.2 — cierre incremental
Base: commit 1c27962 (Beta 1). No nuevas dependencias. Ejecutar `npm install --package-lock-only --ignore-scripts`, `npm test` y `npm run build`. Esperadas 30 pruebas. Mantener el workflow multiplataforma existente.
- Exportación XLSX real en ventas y reportes, además del CSV; conserva filtros, importes numéricos, costos desconocidos vacíos y delivery una sola vez por venta. Datos de texto no se convierten en fórmulas.
- Rutas hash de catálogo, favoritos, pedidos y administración; conserva enlaces anteriores. No usa React Router todavía. Probar navegación Atrás/Adelante, cierres de diálogos y recarga.
- Actualización de caché offline PWA; no añade transacciones offline.
- No apto para producción. La autenticación, autorización, almacenamiento y ventas siguen simulados en navegador. API real, modularización completa, pruebas E2E y actualización de las acciones GitHub pendientes.
- Pruebas unitarias ejecutadas: 30/30. XLSX abierto programáticamente con openpyxl. Compilación integral pendiente del entorno con dependencias y CI; no introducir datos reales.
