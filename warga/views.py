from django.views.generic import ListView, DetailView
from .models import Warga, Pengaduan


class WargaListView(ListView):
    model = Warga
    template_name = 'warga/daftar_warga.html'
    context_object_name = 'daftar_warga'


class WargaDetailView(DetailView):
    model = Warga
    template_name = 'warga/warga_detail.html'
    context_object_name = 'warga'


# ✅ View baru untuk menampilkan semua pengaduan
class PengaduanListView(ListView):
    model = Pengaduan
    template_name = 'warga/pengaduan_list.html'
    context_object_name = 'daftar_pengaduan'
