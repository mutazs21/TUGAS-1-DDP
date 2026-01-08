from django.shortcuts import render
from django.http import HttpResponse    
from django.template import loader

# Create your views here.

def home(request):
    """
    View untuk halaman Home
    Menampilkan profil singkat dan pengenalan diri
    """
    context = {
        'page_title': 'Home',
        'nama': 'Mumtaaz Shidqon',
        'profesi': 'Web Developer & UI/UX Enthusiast',
    }
    return render(request, 'home.html', context)

def about(request):
    """
    View untuk halaman About Me
    Menampilkan riwayat pendidikan dan organisasi dalam bentuk tabel
    """
    
    # Data Riwayat Pendidikan
    pendidikan = [
        {
            'tahun': '2021 - Sekarang',
            'jenjang': 'S1 (Sarjana)',
            'institusi': 'Universitas Indonesia',
            'jurusan': 'Teknik Informatika'
        },
        {
            'tahun': '2018 - 2021',
            'jenjang': 'SMA',
            'institusi': 'SMAN 8 Jakarta',
            'jurusan': 'IPA'
        },
        {
            'tahun': '2015 - 2018',
            'jenjang': 'SMP',
            'institusi': 'SMPN 115 Jakarta',
            'jurusan': '-'
        },
        {
            'tahun': '2009 - 2015',
            'jenjang': 'SD',
            'institusi': 'SDN Menteng 01',
            'jurusan': '-'
        }
    ]
    
    # Data Organisasi
    organisasi = [
        {
            'tahun': '2023 - 2024',
            'nama': 'Himpunan Mahasiswa Informatika',
            'jabatan': 'Ketua Divisi IT',
            'deskripsi': 'Mengelola website dan sistem informasi himpunan'
        },
        {
            'tahun': '2022 - 2023',
            'nama': 'Google Developer Student Club',
            'jabatan': 'Core Team Member',
            'deskripsi': 'Mengadakan workshop dan bootcamp untuk mahasiswa'
        },
        {
            'tahun': '2022 - 2023',
            'nama': 'BEM Fakultas Teknik',
            'jabatan': 'Staff Ahli Teknologi',
            'deskripsi': 'Membantu digitalisasi kegiatan BEM'
        },
        {
            'tahun': '2021 - 2022',
            'nama': 'Unit Kegiatan Mahasiswa (UKM) Coding',
            'jabatan': 'Anggota Aktif',
            'deskripsi': 'Mengikuti pelatihan dan kompetisi programming'
        },
        {
            'tahun': '2019 - 2021',
            'nama': 'OSIS SMAN 8 Jakarta',
            'jabatan': 'Wakil Ketua',
            'deskripsi': 'Mengkoordinir kegiatan siswa dan event sekolah'
        }
    ]
    
    context = {
        'page_title': 'About Me',
        'pendidikan': pendidikan,
        'organisasi': organisasi,
    }
    return render(request, 'about.html', context)

def gallery(request):
    """
    View untuk halaman Gallery
    Menampilkan dokumentasi kegiatan dalam bentuk gambar
    """
    
    # Data Gallery (minimal 3 gambar)
    gallery_items = [
        {
            'title': 'Coding Camp 2025',
            'image': 'https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=600',
            'description': 'Kegiatan workshop selama 4 bulan. Mengajarkan dasar-dasar HTML, CSS, JavaScript dan yang terpenting Machine Learning',
            'date': 'Januari - April 2025'
        },
        {
            'title': 'PKL SMK',
            'image': 'https://images.unsplash.com/photo-1531482615713-2afd69097998?w=600',
            'description': 'Praktik kerja lapangan di SMK untuk memperoleh pengalaman langsung dalam dunia kerja.',
            'date': 'Juli - November 2024'
        },
        {
            'title': 'Designer Grafis di BTN Huwaiza',
            'image': 'https://images.unsplash.com/photo-1552664730-d307ca884978?w=600',
            'description': 'Membuat desain grafis untuk kebutuhan promosi dan branding perusahaan.',
            'date': 'Februari - Maret 2025'
        },
    ]
    
    context = {
    'page_title': 'Gallery',
    'gallery_items': gallery_items,
    }
    return render(request, 'gallery.html', context)