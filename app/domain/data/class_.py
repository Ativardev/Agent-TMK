# app/domain/data/niza_classes.py
from typing import List, Dict

NIZA_CLASSES: List[Dict[str, str]] = [
    # PRODUCTOS (Clases 1-34)
    {
        "clase": "1",
        "descripcion": "Productos químicos para la industria, la ciencia y la fotografía, así como para la agricultura, la horticultura y la silvicultura; resinas artificiales en bruto, materias plásticas en bruto; compuestos para la extinción de incendios y la prevención de incendios; preparaciones para templar y soldar metales; sustancias para curtir cueros y pieles de animales; adhesivos (pegamentos) para la industria; compost, abonos, fertilizantes; preparaciones biológicas para la industria y la ciencia",
        "tipo": "productos",
    },
    {
        "clase": "2",
        "descripcion": "Pinturas, barnices, lacas; productos contra la herrumbre y el deterioro de la madera; colorantes, tintes; tintas de imprenta, tintas de marcado y tintas de grabado; resinas naturales en bruto; metales en hojas y en polvo para la pintura, la decoración, la imprenta y trabajos artísticos.",
        "tipo": "productos",
    },
    {
        "clase": "3",
        "descripcion": "Productos cosméticos y preparaciones de tocador no medicinales; dentífricos no medicinales; perfumes; preparaciones para blanquear y otras sustancias para lavar la ropa; preparaciones para limpiar, pulir y raspar.",
        "tipo": "productos",
    },
    {
        "clase": "4",
        "descripcion": "Aceites y grasas para uso industrial, ceras; lubricantes; compuestos para absorber, rociar y asentar el polvo; combustibles y materiales de alumbrado; velas y mechas de iluminación.",
        "tipo": "productos",
    },
    {
        "clase": "5",
        "descripcion": "Productos farmacéuticos, preparaciones para uso médico y veterinario; preparaciones higiénicas para uso médico; alimentos y sustancias dietéticas para uso médico o veterinario, alimentos para bebés; suplementos alimenticios para personas o animales; esparadrapos, material para apósitos; materiales para empastes dentales, cera dental; desinfectantes; preparaciones para eliminar animales dañinos; fungicidas, herbicidas.",
        "tipo": "productos",
    },
    {
        "clase": "6",
        "descripcion": "Metales comunes y sus aleaciones, menas; materiales de construcción metálicos; construcciones transportables metálicas; cables e hilos metálicos no eléctricos; pequeños artículos de ferretería metálicos; contenedores metálicos de almacenamiento y transporte; cajas de caudales.",
        "tipo": "productos",
    },
    {
        "clase": "7",
        "descripcion": "Máquinas, máquinas herramientas y herramientas mecánicas; motores, excepto motores para vehículos terrestres; acoplamientos y elementos de transmisión, excepto para vehículos terrestres; instrumentos agrícolas que no sean herramientas de mano accionadas manualmente; incubadoras de huevos; distribuidores automáticos.",
        "tipo": "productos",
    },
    {
        "clase": "8",
        "descripcion": "Herramientas e instrumentos de mano accionados manualmente; artículos de cuchillería, tenedores y cucharas; armas blancas; maquinillas de afeitar.",
        "tipo": "productos",
    },
    {
        "clase": "9",
        "descripcion": "Aparatos e instrumentos científicos, de investigación, de navegación, geodésicos, fotográficos, cinematográficos, audiovisuales, ópticos, de pesaje, de medición, de señalización, de detección, de pruebas, de inspección, de salvamento y de enseñanza; aparatos e instrumentos de conducción, distribución, transformación, acumulación, regulación o control de la distribución o del consumo de electricidad; aparatos e instrumentos de grabación, transmisión, reproducción o tratamiento de sonidos, imágenes o datos; archivos multimedia grabados o descargables, software, soportes de registro y almacenamiento digitales o análogos vírgenes; mecanismos para aparatos que funcionan con monedas; cajas registradoras, dispositivos de cálculo; ordenadores y periféricos de ordenador; trajes de buceo, máscaras de buceo, tapones para los oídos para buceo, pinzas nasales para submarinistas, guantes de buceo, aparatos de respiración para la natación subacuática; extintores.",
        "tipo": "productos",
    },
    {
        "clase": "10",
        "descripcion": "Aparatos e instrumentos quirúrgicos, médicos, odontológicos y veterinarios; miembros, ojos y dientes artificiales; gafas de óptica, lentes de contacto y gafas de sol; artículos ortopédicos; material de sutura; dispositivos terapéuticos y de asistencia para personas con discapacidad; aparatos de masaje; aparatos, dispositivos y artículos de puericultura; aparatos, dispositivos y artículos para actividades sexuales.",
        "tipo": "productos",
    },
    {
        "clase": "11",
        "descripcion": "Aparatos e instalaciones de alumbrado, calefacción, enfriamiento, producción de vapor, cocción, secado, ventilación y distribución de agua, así como instalaciones sanitarias.",
        "tipo": "productos",
    },
    {
        "clase": "12",
        "descripcion": "Vehículos; aparatos de locomoción terrestre, aérea o acuática.",
        "tipo": "productos",
    },
    {
        "clase": "13",
        "descripcion": "Armas de fuego; municiones y proyectiles; explosivos; fuegos artificiales.",
        "tipo": "productos",
    },
    {
        "clase": "14",
        "descripcion": "Metales preciosos y sus aleaciones; artículos de joyería, piedras preciosas y semipreciosas; artículos de relojería e instrumentos cronométricos.",
        "tipo": "productos",
    },
    {
        "clase": "15",
        "descripcion": "Instrumentos musicales; atriles para partituras y soportes para instrumentos musicales; batutas.",
        "tipo": "productos",
    },
    {
        "clase": "16",
        "descripcion": "Papel y cartón; productos de imprenta; material de encuadernación; fotografías; artículos de papelería y artículos de oficina, excepto muebles; adhesivos (pegamentos) de papelería o para uso doméstico; material de dibujo y material para artistas; pinceles; material de instrucción y material didáctico; hojas, películas y bolsas de materias plásticas para embalar y empaquetar; caracteres de imprenta, clichés de imprenta.",
        "tipo": "productos",
    },
    {
        "clase": "17",
        "descripcion": "Caucho, gutapercha, goma, amianto y mica en bruto o semielaborados, así como sucedáneos de estos materiales; materias plásticas y resinas en forma extrudida utilizadas en procesos de fabricación; materiales para calafatear, estopar y aislar; tuberías, tubos y mangueras flexibles no metálicos.",
        "tipo": "productos",
    },
    {
        "clase": "18",
        "descripcion": "Cuero y cuero de imitación; pieles de animales; artículos de equipaje y bolsas de transporte; paraguas y sombrillas de paseo; bastones; fustas, arneses y artículos de guarnicionería; collares, correas y ropa para animales.",
        "tipo": "productos",
    },
    {
        "clase": "19",
        "descripcion": "Materiales de construcción no metálicos; tuberías rígidas no metálicas para la construcción; asfalto, pez, alquitrán y betún; construcciones transportables no metálicas; monumentos no metálicos.",
        "tipo": "productos",
    },
    {
        "clase": "20",
        "descripcion": "Muebles, espejos, marcos; contenedores no metálicos de almacenamiento o transporte; hueso, cuerno, ballena o nácar, en bruto o semielaborados; conchas; espuma de mar; ámbar amarillo.",
        "tipo": "productos",
    },
    {
        "clase": "21",
        "descripcion": "Utensilios y recipientes para uso doméstico y culinario; utensilios de cocina y vajilla, excepto tenedores, cuchillos y cucharas; peines y esponjas; cepillos; materiales para fabricar cepillos; material de limpieza; vidrio en bruto o semielaborado, excepto vidrio de construcción; artículos de cristalería, porcelana y loza.",
        "tipo": "productos",
    },
    {
        "clase": "22",
        "descripcion": "Cuerdas y cordeles; redes; tiendas de campaña y lonas; toldos de materias textiles o sintéticas; velas de navegación; sacos de gran capacidad para transportar y almacenar productos a granel; materiales de acolchado y relleno, excepto papel, cartón, caucho o materias plásticas; materias textiles fibrosas en bruto y sus sucedáneos.",
        "tipo": "productos",
    },
    {
        "clase": "23",
        "descripcion": "Hilos e hilados para uso textil.",
        "tipo": "productos",
    },
    {
        "clase": "24",
        "descripcion": "Tejidos y sus sucedáneos; ropa de hogar; cortinas de materias textiles o de materias plásticas.",
        "tipo": "productos",
    },
    {
        "clase": "25",
        "descripcion": "Prendas de vestir, calzado, artículos de sombrerería.",
        "tipo": "productos",
    },
    {
        "clase": "26",
        "descripcion": "Encajes y bordados, así como cintas y lazos de mercería; botones, ganchos y ojetes, alfileres y agujas; flores artificiales; adornos para el cabello; cabello postizo.",
        "tipo": "productos",
    },
    {
        "clase": "27",
        "descripcion": "Alfombras, felpudos, esteras y esterillas, linóleo y otros revestimientos de suelos; tapices murales que no sean de materias textiles.",
        "tipo": "productos",
    },
    {
        "clase": "28",
        "descripcion": "Juegos y juguetes; aparatos de videojuegos; artículos de gimnasia y deporte; adornos para árboles de Navidad.",
        "tipo": "productos",
    },
    {
        "clase": "29",
        "descripcion": "Carne, pescado, carne de ave y carne de caza; extractos de carne para uso culinario; frutas, verduras, hortalizas y legumbres, y algas en conserva, congeladas, secas y cocidas; jaleas, mermeladas, compotas; huevos; leche, quesos, mantequilla, yogur y otros productos lácteos; aceites y grasas para uso alimenticio.",
        "tipo": "productos",
    },
    {
        "clase": "30",
        "descripcion": "Café, té, cacao y sus sucedáneos; arroz, pastas alimenticias y fideos; tapioca y sagú; harinas y preparaciones a base de cereales; pan, productos de pastelería y confitería; chocolate; helados cremosos, sorbetes y otros helados; azúcar, miel, melaza; levadura, polvos de hornear; sal, productos para sazonar, especias, hierbas en conserva; vinagre, salsas y otros condimentos; hielo.",
        "tipo": "productos",
    },
    {
        "clase": "31",
        "descripcion": "Productos agrícolas, acuícolas, hortícolas y forestales en bruto y sin procesar; granos y semillas en bruto o sin procesar; frutas y verduras, hortalizas y legumbres frescas, hierbas aromáticas frescas; plantas y flores naturales; bulbos, plantones y semillas para plantar; animales vivos; productos alimenticios y bebidas para animales; malta.",
        "tipo": "productos",
    },
    {
        "clase": "32",
        "descripcion": "Cervezas; bebidas sin alcohol; aguas minerales y carbonatadas; bebidas a base de frutas y zumos de frutas; siropes y otras preparaciones para elaborar bebidas sin alcohol.",
        "tipo": "productos",
    },
    {
        "clase": "33",
        "descripcion": "Bebidas alcohólicas, excepto cervezas; preparaciones alcohólicas para elaborar bebidas.",
        "tipo": "productos",
    },
    {
        "clase": "34",
        "descripcion": "Tabaco y sucedáneos del tabaco; cigarrillos y puros; cigarrillos electrónicos y vaporizadores bucales para fumadores; artículos para fumadores; cerillas.",
        "tipo": "productos",
    },
    # SERVICIOS (Clases 35-45)
    {
        "clase": "35",
        "descripcion": "Publicidad; gestión, organización y administración de negocios comerciales; trabajos de oficina.",
        "tipo": "servicios",
    },
    {
        "clase": "36",
        "descripcion": "Servicios financieros, monetarios y bancarios; servicios de seguros; servicios inmobiliarios.",
        "tipo": "servicios",
    },
    {
        "clase": "37",
        "descripcion": "Servicios de construcción; servicios de instalación y reparación; extracción minera, perforación de gas y de petróleo.",
        "tipo": "servicios",
    },
    {
        "clase": "38",
        "descripcion": "Servicios de telecomunicaciones.",
        "tipo": "servicios",
    },
    {
        "clase": "39",
        "descripcion": "Transporte; embalaje y almacenamiento de mercancías; organización de viajes.",
        "tipo": "servicios",
    },
    {
        "clase": "40",
        "descripcion": "Tratamiento de materiales; reciclaje de residuos y desechos; purificación del aire y tratamiento del agua; servicios de impresión; conservación de alimentos y bebidas.",
        "tipo": "servicios",
    },
    {
        "clase": "41",
        "descripcion": "Educación; formación; servicios de entretenimiento; actividades deportivas y culturales.",
        "tipo": "servicios",
    },
    {
        "clase": "42",
        "descripcion": "Servicios científicos y tecnológicos, así como servicios de investigación y diseño conexos; servicios de análisis industrial, investigación industrial y diseño industrial; control de calidad y servicios de autenticación; diseño y desarrollo de hardware y software.",
        "tipo": "servicios",
    },
    {
        "clase": "43",
        "descripcion": "Servicios de restauración (alimentación); hospedaje temporal.",
        "tipo": "servicios",
    },
    {
        "clase": "44",
        "descripcion": "Servicios médicos; servicios veterinarios; tratamientos de higiene y belleza para personas o animales; servicios de agricultura, acuicultura, horticultura y silvicultura.",
        "tipo": "servicios",
    },
    {
        "clase": "45",
        "descripcion": "Servicios jurídicos; servicios de seguridad para la protección física de bienes materiales y personas; servicios de clubes de encuentro, servicios de redes sociales en línea; servicios funerarios; cuidado de niños a domicilio.",
        "tipo": "servicios",
    },
]
