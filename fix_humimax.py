import os

def update_humimax_html():
    file_path = "humimax.html"
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    # Change theme
    html = html.replace('data-theme="potamax"', 'data-theme="humimax"')
    html = html.replace('<script src="potamax.js" defer></script>', '<script src="humimax.js" defer></script>')

    # Meta
    html = html.replace('HumiMax™ es un detergente agrícola potásico hiper-concentrado. Elimina plagas por asfixia y mejora el vigor foliar sin dejar residuos.',
                        'HumiMax™ es materia y carbón orgánico líquido de alta pureza. Desbloquea nutrientes y mejora la capacidad de intercambio catiónico.')
    
    # Hero Title and Subtitle
    html = html.replace('La Revolución en Protección de Cultivos<br>\n                <em>con Nanotecnología de Titanio</em>',
                        'Regenerador Edáfico Biorracional<br>\n                <em>Ácidos Húmicos, Fúlvicos y Extracto de Leonardita</em>')
    html = html.replace('<strong>Jabón Potásico Agrícola de alta concentración.</strong> Actúa por contacto físico puro \n                (asfixia) eliminando plagas sin generar resistencia, y funciona como fotoprotector.',
                        '<strong>Materia y carbón orgánico líquido de alta pureza.</strong> Desbloquea nutrientes retenidos en el suelo y alimenta directamente a la microbiota benéfica repoblando terrenos compactados.')
    
    # Hero Stats - HumiMax doesn't kill pests, so stats should change
    html = html.replace('Amenazas controladas', 'Nutrientes desbloqueados')
    html = html.replace('Concentración activa', '% Solubilidad en Agua')
    html = html.replace('data-target="20"', 'data-target="100"')
    html = html.replace('Acción dual', 'Litros por Hectárea')
    html = html.replace('data-target="50"', 'data-target="15"')
    
    # Hero Image
    html = html.replace('assets/potamax_hero.webp', 'humimax_bidon_20l.png')
    html = html.replace('Galón HumiMax en Tierra', 'Caneca de HumiMax 20L')
    html = html.replace('Ventaja Fotoprotectora UV + Asfixia', 'Regeneración Pura desde la Raíz')

    # Product Intro
    html = html.replace('Bloqueador UV.<br>Poder Limpiador.', 'Carbono Puro.<br>Regeneración Viva.')
    html = html.replace('<strong>HumiMax™</strong> es un jabón agrícola potásico de alta concentración potenciado con TITANIO. \n                        Actúa por contacto físico puro (asfixia), reblandeciendo el exoesqueleto y bloqueando los espiráculos de\n                        insectos de cutícula blanda (Mosca blanca, trips, pulgones).',
                        '<strong>HumiMax™</strong> es materia y carbón orgánico líquido de alta pureza, proveniente de fósiles vegetales (Leonardita). Este potente regenerador biológico desbloquea nutrientes retenidos en el suelo y mejora la capacidad de intercambio catiónico (CIC).')
    html = html.replace('Su fórmula no ataca el sistema nervioso, por lo que <strong>nunca genera resistencia</strong>, y el agregado del Titanio\n                        estimula la biosíntesis de clorofila y actúa como <em>fotoprotector</em> supremo ante el estrés hídrico.',
                        'Alimenta directamente a la microbiota benéfica del terreno, ayudando sustancialmente a la <strong>recuperación natural</strong> de los suelos agrícolas que se encuentran extenuados, agotados o extremadamente compactados.')
    html = html.replace('<li class="feature-item"><span class="feature-icon">✦</span> Acción física total: Insecticidad cero resistencia.</li>\n                        <li class="feature-item"><span class="feature-icon">✦</span> Coadyuvante de Élite: rompe tensión superficial para esparcir mezcla.</li>\n                        <li class="feature-item"><span class="feature-icon">✦</span> Lava fumagina dejada por mosca blanca destapando estomas.</li>\n                        <li class="feature-item"><span class="feature-icon">✦</span> Envases de 1L, Galón y Caneca de 20L.</li>',
                        '<li class="feature-item"><span class="feature-icon">✦</span> Desbloqueo Nutricional: Libera Fósforo y Hierro atrapados.</li>\n                        <li class="feature-item"><span class="feature-icon">✦</span> Estructura Física: Agrupa arcilla y crea poros para aireación.</li>\n                        <li class="feature-item"><span class="feature-icon">✦</span> Resistencia Salina: Mitiga excesos de sodio por químicos.</li>\n                        <li class="feature-item"><span class="feature-icon">✦</span> Presentación exclusiva en Caneca de 20 Litros.</li>')

    # Benefits
    html = html.replace('Regeneración total.<br>Resultados reales.', 'Recuperación Edáfica.<br>Resultados Desde la Raíz.')
    # Card 1 (Biological Activation) -> Keep title Activación Biológica, change text
    html = html.replace('El Leonardita pura, reduciendo el estrés por radiación solar extrema mientras estimula la fotosíntesis en épocas de sequía.',
                        'El carbono y los ácidos fúlvicos son el "alimento base" para activar microorganismos benéficos y revitalizar la rizosfera.')
    html = html.replace('Resistencia Activa Estival', 'Microbiota Viva')
    # Card 2 (Desbloqueo Nutricional) -> Keep title Desbloqueo Nutricional, text is already correct actually! (Wait, I replaced it from potamax. Let me check humimax.html. Ah, in humimax.html I did that earlier, wait, no, Potamax didn\'t have "Desbloqueo Nutricional" originally, it had "Desbloqueo Nutricional" because I replaced it globally!)
    # Actually, let me just replace the sections safely.
    html = html.replace('assets/potamax_uv_shield.webp', 'assets/benefits_shield.png')
    html = html.replace('assets/potamax_asphyxia.webp', 'assets/benefits_energy.png')
    html = html.replace('assets/potamax_wash.webp', 'assets/nutriquel_roots.png')
    
    html = html.replace('Cero Inmunidad', 'Disponibilidad Inmediata')
    html = html.replace('Respiración Activa', 'Suelo Esponjoso')

    # Highlights
    html = html.replace('Cero resistencia residual', 'Aplicación Edáfica y Fertirriego')
    
    # Science section
    html = html.replace('Biotecnología<br>de precisión.', 'Fósiles Vegetales<br>de alta pureza.')
    html = html.replace('assets/potamax_bottle.webp', 'humimax_bidon_20l.png')
    html = html.replace('Bidón HumiMax Transparente', 'Caneca 20L HumiMax')
    
    html = html.replace('<h3>Ácidos Grasos Saponificados</h3>\n                            <p>Estructuras lipídicas que rompen la tensión superficial del agua y degradan la barrera lipofílica de los insectos blandos y huevecillos.</p>',
                        '<h3>Extracto Húmico Total</h3>\n                            <p>Materia orgánica rica en carbono proveniente de Leonardita, que actúa como el puente principal para que las plantas puedan alimentarse.</p>')
    html = html.replace('<h3>Nanotecnología de Titanio</h3>\n                            <p>Partículas sub-microscópicas de Ti que actúan como espejo reflectivo UV, estimulando cloroplastos para una fotosíntesis acelerada y recuperando tejido en estrés.</p>',
                        '<h3>Ácidos Húmicos Acumulados</h3>\n                            <p>Cadenas moleculares pesadas que reestructuran físicamente la tierra, agarrando las partículas de arcilla y devolviendo la porosidad y retención de humedad al terreno duro.</p>')
    html = html.replace('<h3>Acción Tensoactiva Pura</h3>\n                            <p>Funciona simultáneamente como insecticida y coadyuvante supremo. Al integrarlo con otros productos, asegura una adhesión foliar de grado premium.</p>',
                        '<h3>Ácidos Fúlvicos Rápidos</h3>\n                            <p>Moléculas de acción ultra rápida que quelatan (atrapan) el Hierro y el Fósforo bloqueado por pH extremo, metiéndolos directamente por las raíces de la planta.</p>')

    # Specs table
    html = html.replace('1 L, Galón y Caneca de 20 L', 'Caneca de 20 Litros')
    html = html.replace('Sales potásicas de ácidos grasos (50%)', 'Extracto Húmico Total (Leonardita)')
    html = html.replace('Titanio (2.5%)', 'Carbono Orgánico')
    html = html.replace('9.0 – 10.0', 'pH Balanceado')
    html = html.replace('0.98 g/ml', 'Alta')
    html = html.replace('Líquido viscoso y humectado', 'Líquido oscuro denso')
    html = html.replace('Característico / Inodoro suave', 'Orgánico característico')
    html = html.replace('Alta solubilidad en agua', '100% Soluble en Agua')

    # Accordions
    html = html.replace('Sales potásicas de ácidos grasos funcionales — <strong>50% p/p</strong></p>\n                                <p>Nanopartículas de Titanio fotoprotector — <strong>2.5% p/p</strong></p>\n                                <p>Formulantes tensoactivos estabilizados — <strong>47.5% p/p</strong>',
                        'Extracto Húmico Total (EHT) de Leonardita</p>\n                                <p>Ácidos Húmicos y Ácidos Fúlvicos</p>\n                                <p>Materia Orgánica y Carbono</p>')
    
    html = html.replace('<strong>Aplicación Edáfica:</strong> 2 a 5 Litros / Hectárea. Ideal aplicar sobre suelo húmedo para facilitar la penetración al perfil radicular.</p>\n                                <p><strong>Fertirriego (Sistemas de Riego):</strong> 1 al mes, 2 Litros / Hectárea. Inyectar en el último tercio del ciclo de riego para evitar lavado por lixiviación.</p>\n                                <p><strong>Metodología:</strong> Aplicación foliar directa asegurando cobertura de envés en hojas.</p>\n                                <p><strong>Recuperación de Suelos Salinos:</strong> 5 - 10 Litros / Hectárea. Realizar lavados pesados posteriores a la aplicación para lavar sales desplazadas.',
                        '<strong>Aplicación Edáfica (Drench / Corona):</strong> 2 a 5 Litros / Hectárea, según la necesidad del cultivo. Aplicar sobre suelo húmedo.</p>\n                                <p><strong>Fertirriego:</strong> 1 a 2 Litros / Hectárea mensualmente. Inyectar en el último tercio del ciclo para evitar lixiviación.</p>\n                                <p><strong>Suelos Salinos:</strong> Formidable para mitigar los efectos tóxicos de suelos llenos de sodio y químicos.')

    html = html.replace('<strong>Compatibilidad:</strong> Se puede mezclar con insecticidas para romper caparazones y potenciar químicos.</p>\n                                <p><strong>Efecto Wash:</strong> Lava la melaza (Fumagina) dejada por la mosca y chinches.</p>\n                                <p><strong>Sin Resistencia:</strong> Acción por contacto físico puro, el insecto no puede desarrollar ninguna inmunidad.</p>\n                                <p><strong>Cero Carencia:</strong> Puede aplicarse e inmediatamente recolectar la cosecha.',
                        '<strong>Sinergia Biológica:</strong> Excelente compatibilidad con fertilizantes líquidos (NPK) y microorganismos como Trichoderma o Micorrizas.</p>\n                                <p><strong>Aumento de CIC:</strong> Sube la Capacidad de Intercambio Catiónico para no desperdiciar fertilizantes.</p>\n                                <p><strong>Precauciones:</strong> Prudencia al mezclar con soluciones de pH extremadamente ácido (ej. ácido fosfórico) para no flocular los ácidos húmicos.')

    html = html.replace('Asfixia Física Pura', 'Regeneración Pura')

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)
    
    print("humimax.html updated successfully!")

update_humimax_html()
