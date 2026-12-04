(function () {
    var SUBCATEGORIAS = {
        "Insumos Agricolas": [
            "Fertilizantes y abonos",
            "Herbicidas",
            "Insecticidas y acaricidas",
            "Fungicidas y bactericidas",
            "Coadyuvantes y reguladores fisiologicos",
            "Bioinsumos y control biologico",
            "Sustratos, turbas y enmiendas de suelo"
        ],
        "Semillas y Material Vegetal": [
            "Semillas de hortalizas",
            "Semillas de cereales y leguminosas",
            "Semillas de pastos y forrajes",
            "Tuberculos y plantulas"
        ],
        "Nutricion Animal": [
            "Concentrados para bovinos",
            "Concentrados para aves",
            "Concentrados para porcinos",
            "Concentrados para equinos y especies menores",
            "Sales mineralizadas y bloques nutricionales",
            "Suplementos y premezclas vitaminicas"
        ],
        "Salud Animal y Veterinaria": [
            "Antibioticos y antiinflamatorios",
            "Antiparasitarios internos y externos",
            "Vacunas y biologicos",
            "Vitaminas, sueros y reconstituyentes",
            "Desinfectantes y cicatrizantes",
            "Instrumental veterinario"
        ],
        "Herramientas y Maquinaria": [
            "Herramientas manuales",
            "Equipos de fumigacion",
            "Maquinaria liviana",
            "Equipos de ordeño y lecheria"
        ],
        "Riego e Infraestructura Agropecuaria": [
            "Sistemas de riego",
            "Cercas electricas",
            "Comederos, bebederos y saladeros",
            "Plasticos de invernadero, polisombras y empaques"
        ],
        "Mascotas y Linea Domestica": [
            "Alimento para perros y gatos",
            "Medicamentos e higiene para mascotas",
            "Control de plagas domesticas"
        ]
    };

    function llenarSubcategorias() {
        var categoria = document.getElementById('id_categoria');
        var subcategoria = document.getElementById('id_subcategoria');
        if (!categoria || !subcategoria) {
            return;
        }

        var valorActual = subcategoria.value;
        var opciones = SUBCATEGORIAS[categoria.value] || [];

        subcategoria.innerHTML = '';
        var vacio = document.createElement('option');
        vacio.value = '';
        vacio.textContent = '---------';
        subcategoria.appendChild(vacio);

        opciones.forEach(function (nombre) {
            var opcion = document.createElement('option');
            opcion.value = nombre;
            opcion.textContent = nombre;
            if (nombre === valorActual) {
                opcion.selected = true;
            }
            subcategoria.appendChild(opcion);
        });
    }

    document.addEventListener('DOMContentLoaded', function () {
        var categoria = document.getElementById('id_categoria');
        if (!categoria) {
            return;
        }
        categoria.addEventListener('change', llenarSubcategorias);
        llenarSubcategorias();
    });
})();
