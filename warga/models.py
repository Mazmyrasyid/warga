from django.db import models

class Warga(models.Model):
    nama_lengkap = models.CharField(max_length=100)
    nik = models.CharField(max_length=16, unique=True)
    alamat = models.TextField()
    tempat_lahir = models.CharField(max_length=100)
    tanggal_lahir = models.DateField()
    pekerjaan = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_lengkap


# ✅ Tambahkan model ini di bawahnya
class Pengaduan(models.Model):
    STATUS_CHOICES = [
        ('BARU', 'Baru'),
        ('DIPROSES', 'Diproses'),
        ('SELESAI', 'Selesai'),
    ]
    
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='BARU')
    tanggal_lapor = models.DateTimeField(auto_now_add=True)
    
    pelapor = models.ForeignKey(Warga, on_delete=models.CASCADE, related_name='pengaduan')

    def __str__(self):
        return self.judul
