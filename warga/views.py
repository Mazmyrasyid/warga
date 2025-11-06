from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Warga

# Menampilkan daftar warga
class WargaListView(ListView):
    model = Warga
    template_name = 'warga/daftar_warga.html'  # Template untuk daftar warga
    context_object_name = 'daftar_warga'       # Nama variabel yang digunakan di template

# Menampilkan detail warga
class WargaDetailView(DetailView):
    model = Warga
    template_name = 'warga/warga_detail.html'  # Template untuk halaman detail warga
    context_object_name = 'warga'              # Nama variabel untuk objek tunggal di template
