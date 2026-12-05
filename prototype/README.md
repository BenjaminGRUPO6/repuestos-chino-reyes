# Repuestos Chino Reyes — Frontend V1.0
Prototipo navegable, responsive, en español y soles (PEN). Dirección suministrada: Jirón Gálvez 1212. No se presupone distrito, teléfono ni horario.

## Ejecutar en Windows, macOS o Linux
1. Instalar Node.js 18 o posterior.
2. Descomprimir el ZIP y abrir la carpeta `prototype` en VS Code.
3. Abrir terminal y ejecutar `npm run dev`.
4. Abrir http://127.0.0.1:5173 en el navegador. No hay dependencias npm externas; no hace falta `npm install`.
5. Para administración ir a http://127.0.0.1:5173/#/admin. Usuario `admin`, contraseña `Demo1234` (exclusivamente demo).
6. Ejecutar `npm test` para las pruebas de lógica.

## Recorrido sugerido
- Administrador: registrar un repuesto, seleccionar hasta 10 imágenes, elegir la portada desplazando fotos a la izquierda, configurar categorías y ubicaciones; activar/desactivar disponibilidad.
- En Configuración: usar una imagen de prueba para el QR (nunca pagar en esta demo), titular ficticio y tarifas de envío de prueba, o dejar tarifas vacías para cotizar.
- Salir del administrador. Añadir repuestos al carrito, crear una cuenta ficticia, completar entrega y solicitar pedido.
- Si el envío está por cotizar, entrar como administrador, abrir pedido y establecer tarifa. Salir y entrar como cliente para ver el precio final.
- Enviar imagen de comprobante ficticio. Volver como administrador y confirmar o rechazar el comprobante; avanzar preparación, envío y entrega.
- Registrar venta física y, si se agotó el producto, marcarlo agotado. El sistema no descuenta stock numérico.

## Alcance y advertencias
HTML, CSS y JavaScript modular (ES modules), iconos SVG originales embebidos, ilustraciones SVG de ejemplo. No se usó React/Tailwind para evitar dependencias y facilitar una demostración autocontenida; puede migrarse posteriormente. Los datos de demostración viven en localStorage en el mismo navegador y origen. Las cuentas no se sincronizan entre dispositivos. El acceso administrador y el hash local son simulaciones, NO seguridad de producción. Costos y ubicaciones se omiten de las vistas públicas, pero siguen accesibles inspeccionando el almacenamiento local. No introducir datos personales reales ni publicar este prototipo como tienda operativa. La cámara usa un selector de archivo con capture: su comportamiento depende del dispositivo; no se promete acceso directo en PC. El almacenamiento local tiene un límite variable y no sustituye almacenamiento de imágenes en servidor. Los productos, compatibilidades y precios son ficticios. No hay QR real, tarifa real ni pasarela de pago incluida. La recuperación de contraseña y las políticas son pantallas informativas pendientes de backend y definición comercial. No incluye instalación PWA ni dominio desplegado.

## Archivos
- `index.html`: punto de entrada.
- `src/app.js`: interfaces, navegación, formularios, eventos, flujos.
- `src/styles.css`: sistema visual y reglas responsive.
- `src/model.js`: datos ficticios, almacenamiento y reglas de negocio.
- `src/model.test.js`: pruebas unitarias.
- `public/images`: ilustraciones originales de demostración.
- `server.mjs`: servidor local de desarrollo.
- `GUIA_DE_INTEGRACION.md`: contratos propuestos y requisitos de producción.
