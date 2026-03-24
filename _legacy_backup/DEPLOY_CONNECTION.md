# 🚀 Documentación de Despliegue: Sulphomax

## 📌 Contexto
Este archivo fue generado para que cualquier asistente o IA futura comprenda la infraestructura de despliegue del proyecto **Sulphomax**.

## 🔗 Conexión de Plataformas
- **Dominio / URL de Producción:** `https://sulphomax.vercel.app`
- **Plataforma de Hosting:** [Vercel](https://vercel.com)
- **Repositorio de Origen:** GitHub -> `mauriciobustamantegaravito-hubs-projects/sulphomax`
- **Rama principal de despliegue:** `main`

## 🛠️ Cómo funciona el Despliegue (Flujo CI/CD)
El proyecto está vinculado directamente desde Vercel hacia el repositorio en GitHub. **Vercel escucha cualquier cambio (commit) que se haga (push) en la rama `main`** y automáticamente regenera y despliega la nueva versión en la nube, típicamente en cuestión de segundos.

### Pasos exactos para actualizar el sitio web:
1. Asegúrate de estar en el directorio base del proyecto (donde se encuentra el archivo `index.html` y la carpeta `.git`).
2. Realiza tus modificaciones en el código fuente (HTML, CSS, JS).
3. Añade los cambios y haz el commit:
   ```bash
   git add .
   git commit -m "Descripción clara de tu cambio"
   ```
4. Sube (Push) los cambios al repositorio remoto:
   ```bash
   git push origin main
   ```
5. **¡Listo!** Vercel detectará el *push* de GitHub y hará el *re-build* automático.

## 🚨 Notas de configuración anterior
Durante los primeros despliegues de la landing se detectaron problemas menores de ruteo como espacios blancos en los enlaces a imágenes en Vercel (`logo header.png`). 
**Regla Importante:** Vercel es altamente estricto con rutas de archivos URL con espacios (siempre cambiarlos por `-` o usar codificación exacta `%20`). También se ajustaron enlaces de tipo `<a href="#contact">` por el enlace directo de `https://wa.me/573213657236`. Manejar los números con estándar internacional.
