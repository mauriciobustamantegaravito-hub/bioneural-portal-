import os
import re

target_dir = r"c:\Users\Usuario\Downloads\bioneural-portal-final"
html_files = ["index.html", "sulphomax.html", "humimax.html", "entomax.html", "nutriquel.html", "potamax.html"]

chat_snippet = """
<!-- ==========================================
     BIONEURAL N8N WEBCHAT INTEGRATION
     ========================================== -->
<link href="https://cdn.jsdelivr.net/npm/@n8n/chat/dist/style.css" rel="stylesheet" />
<style>
  /* Glassmorphism overrides for n8n native chat */
  .chat-window {
      backdrop-filter: blur(24px) !important;
      -webkit-backdrop-filter: blur(24px) !important;
      border: 1px solid rgba(255,255,255,0.08) !important;
      box-shadow: 0 24px 64px rgba(0,0,0,0.6) !important;
      border-radius: 20px !important;
  }
</style>
<script type="module">
	import { createChat } from 'https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js';

    // Determinar el color de acento según el tema de la páginal actual
    const theme = document.body.getAttribute('data-theme') || 'sulphomax';
    let accentColor = '#C8A227'; // Dorado (Default / Sulphomax)
    
    if(theme === 'corp') accentColor = '#3DAA68'; // Verde Claro
    if(theme === 'entomax') accentColor = '#FF9800'; // Naranja
    if(theme === 'potamax') accentColor = '#3561AB'; // Azul PotaMax
    if(theme === 'nutriquel') accentColor = '#D4AF37'; // Dorado Brillo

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
            fontFamily: 'Montserrat, sans-serif',
            colorMode: 'dark',
            button: {
                backgroundColor: accentColor,
                iconColor: '#FFFFFF'
            },
            chatWindow: {
                backgroundColor: 'rgba(8, 24, 14, 0.90)',
                message: {
                    user: { backgroundColor: accentColor, textColor: '#FFFFFF' },
                    bot: { backgroundColor: 'rgba(255, 255, 255, 0.08)', textColor: '#FFFFFF' }
                }
            }
        }
	});
</script>
</body>
"""

for filename in html_files:
    filepath = os.path.join(target_dir, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Evitar doble inyección
        if "BIONEURAL N8N WEBCHAT" in content:
            print(f"Chat already injected in {filename}")
            continue

        # Inyectar justo antes del cierre de body
        new_content = content.replace("</body>", chat_snippet)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"Successfully injected chat into {filename} with dynamic theme.")
    else:
        print(f"File not found: {filename}")
