from django import forms
from spgdt.models import Pbfree


class AddpbfreeForm(forms.ModelForm):
    class Meta:
        model = Pbfree
        # https://docs.djangoproject.com/en/3.0/ref/forms/widgets/
        # fields = ['nama',
        #           'jk',
        #           'td',
        #           'usia',
        #           'dx',
        #           'alamat',
        #           'nohp',
        #           'tgl'
        #           ]
        fields = '__all__'

        # nama = forms.CharField(
        #     label='Nama Lengkap',
        #     max_length=100,
        #     widget=forms.TextInput(
        #         attrs={
        #             'class': 'form-control',
        #             'placeholder': 'isi nama lengkap anda disini', }
        #     )
        # )
        # jk = forms.ChoiceField(
        #     label='Jenis kelamin',
        #     widget=forms.RadioSelect(),
        #     choices=[
        #         ('L', 'LAKI-LAKI'),
        #         ('P', 'PEREMPUAN')
        #     ]
        # )
        # td = forms.CharField()
        # usia = forms.CharField(
        #     widget=forms.TextInput(
        #         attrs={
        #             'class': 'form-control',
        #             'placeholder': '', }
        #     )
        # )
        # dx = forms.ChoiceField(
        #     label='DIAGNOSA',
        #     widget=forms.RadioSelect(),
        #     choices=[
        #         ('BEROBAT', 'BEROBAT'),
        #         ('VAKSINASI', 'VAKSINASI'),
        #         ('BEROBAT & VAKSINASI', 'BEROBAT & VAKSINASI')
        #     ]
        # )
        # alamat = forms.CharField(
        #     widget=forms.TextInput(
        #         attrs={
        #             'class': 'form-control',
        #             'placeholder': '', }
        #     )
        # )
        # nohp = forms.CharField()
        # TAHUN = range(1940, 2020, 1)
        # tgl = forms.DateField(
        #     widget=forms.SelectDateWidget(
        #         attrs={
        #             'class': 'form-control col-sm-2',
        #         },
        #         years=TAHUN))
