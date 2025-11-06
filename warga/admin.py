from django.contrib import admin
from .models import Warga, Pengaduan  # Tambahkan Pengaduan di sini
from .models import Warga

# Register your models here.
admin.site.register(Warga)
admin.site.register(Pengaduan)