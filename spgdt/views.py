from calendar import month
from multiprocessing import context
from unicodedata import name
from django.shortcuts import render, redirect
from django.http import HttpResponse
from spgdt.forms import AddpbfreeForm

from .models import *
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import JsonResponse
from django.db import connection
import pandas as pd

# NEW ORD DJANGO
from django.db.models import Func, F
from django.db.models.functions import ExtractMonth
from .models import Pbfree, Giat, Telp, Video, Video_giat
from django.http import JsonResponse
from datetime import datetime
from django.db.models import Count
# END NEW ORD DJANGO


def spgdt(request):
    telps = Telp.objects.all()
    context = {'telps': telps}
    return render(request, 'spgdt/main.html', context)


def addspgdt(request):
    pbfrees = Pbfree.objects.all()
    context = {'pbfrees': pbfrees}
    return render(request, 'spgdt/addspgdt.html', context)


def pb(request):
    pbfrees = Pbfree.objects.all()
    form = AddpbfreeForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
    context = {'pbfrees': pbfrees, 'form': form}
    return render(request, 'spgdt/datatables/pbfree.html', context)


def giat(request):
    data = Giat.objects.all()
    context = {'data': data}
    return render(request, 'spgdt/datatables/giat.html', context)


def chart_giat(request):
    # item = Giat.objects.all().values()
    item = Giat.objects.filter(ket='P3K')
    df = pd.DataFrame(item)
    df1 = df.ket.tolist()
    df = df['tgl'].tolist()
    mydict = {
        'df': df,
        'df1': df1
    }
    return render(request, 'spgdt/chart.html', context=mydict)


def chart_pb(request):
    pbfrees = Pbfree.objects.all()
    pbfrees_count = pbfrees.count()  # <-count pengobatan gratis
    giats = Giat.objects.all()
    giats_count = giats.count()  # <-count kegiatan
    telps = Telp.objects.all()
    telps_count = telps.count()  # <-count telp
    videos = Video_giat.objects.all()
    video_count = videos.count()  # <-count video kegiatan

    context = {
        'pbfrees': pbfrees, 'pbfrees_count': pbfrees_count,
        'giats': giats, 'giats_count': giats_count,
        'telps': telps, 'telps_count': telps_count,
        'videos': videos, 'video_count': video_count,
    }
    return render(request, 'spgdt/chart2.html', context)


def get_data(request, *args, **kwargs):
    data = {
        "sales": 100,
        "customers": 10,
    }
    return JsonResponse(data)


# new menggunakan ORM Django untuk mengambil data dari database
def getpb(request):
    if request.method == "GET":
        bulan_mapping = {
            8: "AGUSTUS",
            9: "SEPTEMBER",
            10: "OKTOBER",
            11: "NOVEMBER",
            12: "DESEMBER",
        }

        hasil = []

        for angka_bulan, nama_bulan in bulan_mapping.items():
            total_berobat = Pbfree.objects.filter(
                dx='BEROBAT',
                tgl__month=angka_bulan
            ).count()

            total_vaksin = Pbfree.objects.filter(
                dx='VAKSINASI',
                tgl__month=angka_bulan
            ).count()

            total_berobat_vaksin = Pbfree.objects.filter(
                dx='BEROBAT & VAKSINASI',
                tgl__month=angka_bulan
            ).count()

            hasil.append({
                'bulan': nama_bulan,
                'total_berobat': total_berobat,
                'total_vaksin': total_vaksin,
                'total_berobat_vaksin': total_berobat_vaksin,
            })

        return JsonResponse({
            'sukses': 'yes',
            'pesan': 'blah',
            'data': hasil,
        })


def getgiat(request):
    if request.method == "GET":
        bulan_mapping = {
            1: "JANUARI",
            2: "FEBRUARI",
            3: "MARET",
            4: "APRIL",
            5: "MEI",
            6: "JUNI",
            7: "JULI",
            8: "AGUSTUS",
            9: "SEPTEMBER",
            10: "OKTOBER",
            11: "NOVEMBER",
            12: "DESEMBER",
        }

        hasil = []

        for angka_bulan, nama_bulan in bulan_mapping.items():
            total_keterangan = Giat.objects.filter(
                tgl__month=angka_bulan
            ).count()

            hasil.append({
                'bulan': nama_bulan,
                'total_keterangan': total_keterangan,
            })

        return JsonResponse({
            'sukses': 'yes',
            'pesan': 'blah',
            'data': hasil,
        })


# def gettelp(request):
#     if request.method == "GET":
#         query = """
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'JANUARI' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=1
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'FEBRUARI' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=2
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'MARET' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=3
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'APRIL' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=4
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'MEI' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=5
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'JUNI' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=6
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'JULI' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=7
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'AGUSTUS' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=8
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'SEPTEMBER' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=9
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'OKTOBER' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=10
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'NOVEMBER' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=11
#                     GROUP BY kategori)a
#                     UNION ALL
#                 SELECT a.startcall, SUM(a.total_kategori) total_kategori
#                     FROM
#                     (SELECT 'DESEMBER' AS startcall, count(kategori) total_kategori
#                     FROM spgdt_telp
#                     WHERE MONTH(startcall)=12
#                     GROUP BY kategori)a;
#                     """

#         cursor = connection.cursor()
#         cursor.execute(query)
#         columns = [column[0] for column in cursor.description]
#         rows = cursor.fetchall()
#         obj = []
#         for row in rows:
#             obj.append(dict(zip(columns, row)))
#         return JsonResponse({
#             'sukses': 'yes',
#             'pesan': 'blah',
#             'data': obj,
#         })

class StrToDate(Func):
    function = 'STR_TO_DATE'
    template = "%(function)s(%(expressions)s, '%%Y-%%m-%%d')"


def gettelp(request):
    if request.method == "GET":
        bulan_map = {
            1: 'JANUARI', 2: 'FEBRUARI', 3: 'MARET', 4: 'APRIL',
            5: 'MEI', 6: 'JUNI', 7: 'JULI', 8: 'AGUSTUS',
            9: 'SEPTEMBER', 10: 'OKTOBER', 11: 'NOVEMBER', 12: 'DESEMBER',
        }

        qs = Telp.objects.annotate(
            startcall_date=StrToDate(F('startcall'))
        ).annotate(
            bulan=ExtractMonth('startcall_date')
        ).values('bulan', 'kategori').annotate(
            total_kategori=Count('kategori')
        ).values('bulan', 'total_kategori')

        hasil = {}
        for entry in qs:
            bulan = entry['bulan']
            total = entry['total_kategori']
            hasil[bulan] = hasil.get(bulan, 0) + total

        data = []
        for b in range(1, 13):
            data.append({
                'startcall': bulan_map[b],
                'total_kategori': hasil.get(b, 0)
            })

        return JsonResponse({
            'sukses': 'yes',
            'pesan': 'Data berhasil diambil',
            'data': data,
        })


def dash(request):
    q = request.GET.get('q') if request.GET.get('q') != None else ''
    pbfrees = Pbfree.objects.filter(name__icontains=q)
    return render(request, 'base/dash.html', {'pbfrees': pbfrees})


# menggunakan database local dan file di video di kirimkan ke folder project app
def video(request):
    video = Video.objects.all()
    return render(request, 'spgdt/video.html', {"video": video})


# menggunakan url youtube
def videogiat(request):
    video = Video_giat.objects.all()
    return render(request, 'spgdt/video_url.html', {"video": video})


def tab(request):
    telps = Telp.objects.all()
    context = {'telps': telps}
    return render(request, 'spgdt/table.html', context)
