import os
import re

target_dir = r"c:\Users\Usuario\Downloads\bioneural-portal-final"
html_files = ["index.html", "sulphomax.html", "humimax.html", "entomax.html", "nutriquel.html", "potamax.html"]

chat_snippet_new = """
<!-- ==========================================
     BIONEURAL N8N WEBCHAT INTEGRATION (V2 CSS FIX)
     ========================================== -->
<link href="https://cdn.jsdelivr.net/npm/@n8n/chat/dist/style.css" rel="stylesheet" />
<style>
  :root {
      --chat--color-primary: #C8A227; /* Default Dorado */
      --chat--color-secondary: #0D2818;
      --chat--color-background: transparent;
      --chat--color-font: #ffffff;
      --chat--window--border-radius: 16px;
      --chat--message--bot--background: rgba(28, 225, 106, 0.15);
      --chat--message--bot--color: #ffffff;
      --chat--message--user--background: var(--chat--color-primary);
      --chat--message--user--color: #051024;
  }
  
  [data-theme="corp"] { --chat--color-primary: #3DAA68; }
  [data-theme="entomax"] { --chat--color-primary: #FF9800; }
  [data-theme="potamax"] { --chat--color-primary: #3561AB; }
  [data-theme="nutriquel"] { --chat--color-primary: #D4AF37; }

  /* OVERRIDES PARA EL BOTON ROSA */
  .chat-button {
      background-color: var(--chat--color-primary) !important;
      box-shadow: 0 8px 32px var(--chat--color-primary) !important;
  }
  .chat-button svg { fill: #000000 !important; } /* Icono blanco/negro */
  
  .chat-window {
      backdrop-filter: blur(24px) !important;
      -webkit-backdrop-filter: blur(24px) !important;
      background-color: rgba(6, 18, 10, 0.88) !important; /* Cristal Verde BioNeural */
      border: 1px solid rgba(255,255,255,0.08) !important;
      box-shadow: 0 24px 64px rgba(0,0,0,0.6) !important;
  }
  .chat-header {
      background: linear-gradient(135deg, rgba(13,40,24,0.9), rgba(10,30,16,0.9)) !important;
      border-bottom: 1px solid rgba(255,255,255,0.08) !important;
  }
</style>

<script type="module">
	import { createChat } from 'https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js';

	createChat({
		webhookUrl: 'https://n8n.tusaguacates.com/webhook/bioneural-chat',
        mode: 'window',
        initialMessages: ['¡Hola! Soy tu Asesor Virtual de BioNeural Solutions 🌱 ¿En qué puedo ayudarte hoy?'],
        i18n: {
            en: {
                title: 'Asesor BioNeural',
                subtitle: 'Especialistas en Biotecnología',
                getStarted: 'Iniciar nueva consulta',
                inputPlaceholder: 'Pregúntame sobre un producto...',
            }
        },
        theme: {
            fontFamily: 'Montserrat, sans-serif'
        }
	});
</script>
</body>
"""

# Regex para eliminar el snippet anterior e inyectar el nuevo
pattern = re.compile(r"<!-- ==========================================\s*BIONEURAL N8N WEBCHAT INTEGRATION[\s\S]*?</body>", re.IGNORECASE)

for filename in html_files:
    filepath = os.path.join(target_dir, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        if pattern.search(content):
            new_content = pattern.sub(chat_snippet_new, content)
        else:
            new_content = content.replace("</body>", chat_snippet_new)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Patched CSS/Chat successfully for {filename}")
