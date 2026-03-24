---
description: Cómo desplegar Sulphomax en Producción (Vercel + GitHub)
---
# Flujo de Despliegue a Producción

Este flujo define la regla estricta que todas las IA futuras deben seguir al momento de hacer cambios en la landing de Sulphomax.

// turbo-all
1. Aplica los cambios a los archivos origen (por ejemplo, en `Downloads\sulphomax\index.html`).
2. Sube los cambios al entorno de producción (GitHub) para que Vercel actualice usando comandos:
   ```bash
   git add .
   git commit -m "Se aplican cambios a producción"
   git push origin main
   ```
3. Verifica que Vercel haya reflejado el despliegue correctamente navegando a [https://sulphomax.vercel.app](https://sulphomax.vercel.app) utilizando la herramienta `browser_subagent` u otras.
4. Repórtate con el usuario diciendo EXPRESAMENTE la frase: **"Ya está desplegado en producción"** y cuéntale qué comprobaste.
