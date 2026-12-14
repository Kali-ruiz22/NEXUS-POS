from django.conf import settings
from django.db import models
from django.utils import timezone

class SesionCaja(models.Model):
    ESTADOS = [("ABIERTA", "Abierta"), ("CERRADA", "Cerrada")]
    usuario_apertura = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="cajas_abiertas")
    usuario_cierre = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="cajas_cerradas", null=True, blank=True)
    fecha_apertura = models.DateTimeField(default=timezone.now)
    fecha_cierre = models.DateTimeField(null=True, blank=True)
    efectivo_inicial = models.DecimalField(max_digits=12, decimal_places=2)
    ventas_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    efectivo_esperado = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    efectivo_contado = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    diferencia = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default="ABIERTA")

    class Meta:
        ordering = ["-fecha_apertura"]

    def __str__(self):
        return f"Caja #{self.pk} - {self.estado}"
