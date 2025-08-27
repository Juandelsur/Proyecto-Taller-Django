from django.core.management.base import BaseCommand
from taller.models import Mecanico, Vehiculo, Procedimiento

class Command(BaseCommand):
    help = 'Carga datos de prueba para Mecánico, Vehículo y Procedimiento'

    def handle(self, *args, **kwargs):
        # Crear mecánicos
        m1 = Mecanico.objects.create(nombre='Juan Pérez', contacto='juan@example.com', especialidad='Motor')
        m2 = Mecanico.objects.create(nombre='Ana Gómez', contacto='ana@example.com', especialidad='Frenos')

        # Crear vehículos
        v1 = Vehiculo.objects.create(patente='ABC123', modelo='Toyota Corolla', año=2015, dueño='Carlos Ruiz')
        v2 = Vehiculo.objects.create(patente='XYZ789', modelo='Ford Fiesta', año=2018, dueño='Lucía Torres')

        # Crear procedimientos
        Procedimiento.objects.create(nombre='Cambio de aceite', descripcion='Cambio de aceite y filtro', mecanico=m1, vehiculo=v1)
        Procedimiento.objects.create(nombre='Revisión de frenos', descripcion='Inspección y ajuste de frenos', mecanico=m2, vehiculo=v2)

        self.stdout.write(self.style.SUCCESS('Datos de prueba cargados correctamente.'))
