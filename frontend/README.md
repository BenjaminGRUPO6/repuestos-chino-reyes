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
