# Repuestos Chino Reyes
**Confianza en cada repuesto**

Repositorio privado recomendado. Prototipo local, no apto para producción.

## Ejecutar
```bash
cd prototype
npm run dev
```
Pruebas: `npm test` dentro de prototype.

## Estructura
- `prototype/`: avance funcional HTML/CSS/JS, datos ficticios y autenticación simulada.
- `docs/`: documento maestro V1.1.
- Futuro: `frontend/` React/TypeScript/Tailwind, `backend/` FastAPI, migraciones PostgreSQL.

## Publicar código
Crear un repositorio privado vacío en GitHub, luego desde la raíz ejecutar:
```bash
git init -b main
git add .
git commit -m "chore: establecer linea base del proyecto"
git remote add origin https://github.com/TU_USUARIO/repuestos-chino-reyes.git
git push -u origin main
```
Configurar identidad Git si se solicita. No subir secretos o datos reales. No desplegar la demo comercialmente.
