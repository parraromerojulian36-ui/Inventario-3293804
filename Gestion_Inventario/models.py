from django.db import models


class Producto(models.Model):
    ESTADO_CHOICES = [
        ('ACTIVO', 'Activo'),
        ('INACTIVO', 'Inactivo'),
    ]

    UNIDAD_CHOICES = [
        ('Unidad', 'Unidad'),
        ('Bulto', 'Bulto'),
        ('Saco', 'Saco'),
        ('Kilogramo', 'Kilogramo'),
        ('Gramo', 'Gramo'),
        ('Litro', 'Litro'),
        ('Mililitro', 'Mililitro'),
        ('Galon', 'Galón'),
        ('Frasco', 'Frasco'),
        ('Dosis', 'Dosis'),
        ('Metro', 'Metro'),
        ('Rollo', 'Rollo'),
    ]

    CATEGORIAS = {
        'Insumos Agricolas': [
            'Fertilizantes y abonos',
            'Herbicidas',
            'Insecticidas y acaricidas',
            'Fungicidas y bactericidas',
            'Coadyuvantes y reguladores fisiologicos',
            'Bioinsumos y control biologico',
            'Sustratos, turbas y enmiendas de suelo',
        ],
        'Semillas y Material Vegetal': [
            'Semillas de hortalizas',
            'Semillas de cereales y leguminosas',
            'Semillas de pastos y forrajes',
            'Tuberculos y plantulas',
        ],
        'Nutricion Animal': [
            'Concentrados para bovinos',
            'Concentrados para aves',
            'Concentrados para porcinos',
            'Concentrados para equinos y especies menores',
            'Sales mineralizadas y bloques nutricionales',
            'Suplementos y premezclas vitaminicas',
        ],
        'Salud Animal y Veterinaria': [
            'Antibioticos y antiinflamatorios',
            'Antiparasitarios internos y externos',
            'Vacunas y biologicos',
            'Vitaminas, sueros y reconstituyentes',
            'Desinfectantes y cicatrizantes',
            'Instrumental veterinario',
        ],
        'Herramientas y Maquinaria': [
            'Herramientas manuales',
            'Equipos de fumigacion',
            'Maquinaria liviana',
            'Equipos de ordeño y lecheria',
        ],
        'Riego e Infraestructura Agropecuaria': [
            'Sistemas de riego',
            'Cercas electricas',
            'Comederos, bebederos y saladeros',
            'Plasticos de invernadero, polisombras y empaques',
        ],
        'Mascotas y Linea Domestica': [
            'Alimento para perros y gatos',
            'Medicamentos e higiene para mascotas',
            'Control de plagas domesticas',
        ],
    }

    CATEGORIA_CHOICES = [(c, c) for c in CATEGORIAS.keys()]
    SUBCATEGORIA_CHOICES = [(s, s) for subs in CATEGORIAS.values() for s in subs]

    codigo_barras = models.CharField(max_length=100, unique=True, db_index=True)
    sku_interno = models.CharField(max_length=50, unique=True)
    fecha_vencimiento = models.DateField(blank=True, null=True)
    lote = models.CharField(max_length=100, blank=True, null=True)
    registro_ica = models.CharField(max_length=100, blank=True, null=True)
    nombre_producto = models.CharField(max_length=200)
    categoria = models.CharField(max_length=100, choices=CATEGORIA_CHOICES, blank=True, null=True)
    subcategoria = models.CharField(max_length=150, choices=SUBCATEGORIA_CHOICES, blank=True, null=True)
    marca_modelo = models.CharField(max_length=100, blank=True, null=True)
    descripcion = models.TextField(blank=True, null=True)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    precio_venta = models.DecimalField(max_digits=12, decimal_places=2)
    costo_adquisicion = models.DecimalField(max_digits=12, decimal_places=2)
    stock_actual = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=5)
    ubicacion_bodega = models.CharField(max_length=100, blank=True, null=True)
    unidad_medida = models.CharField(max_length=50, choices=UNIDAD_CHOICES, blank=True, null=True)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='ACTIVO')

    def __str__(self):
        return f"{self.nombre_producto} ({self.codigo_barras})"
