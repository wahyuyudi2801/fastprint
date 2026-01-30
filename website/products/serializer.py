from rest_framework import serializers
from .models import Kategori, Product, Status


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategori
        fields = ['id_kategori', 'nama_kategori']
        read_only_fields = ['id_kategori']

    def validate_nama_kategori(self, value):
        # Logika case-insensitive check tetap bisa dipertahankan di sini
        if Kategori.objects.filter(nama_kategori__iexact=value).exists():
             raise serializers.ValidationError("Kategori dengan nama ini sudah terdaftar.")
        return value


class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = ['id_status', 'nama_status']
        read_only_fields = ['id_status']

    def validate_nama_status(self, value):
        if Status.objects.filter(nama_status__iexact=value).exists():
            raise serializers.ValidationError("Status dengan nama ini sudah terdaftar.")
        return value


class ProductSerializer(serializers.ModelSerializer):
    kategori = serializers.PrimaryKeyRelatedField(
        queryset=Kategori.objects.all(), source='kategori_id'
    )
    status = serializers.PrimaryKeyRelatedField(
        queryset=Status.objects.all(), source='status_id'
    )
    
    nama_kategori = serializers.CharField(
        source='kategori_id.nama_kategori',
        read_only=True
    )
    nama_status = serializers.CharField(
        source='status_id.nama_status',
        read_only=True
    )

    class Meta:
        model = Product
        fields = ['id_produk', 'nama_produk', 'harga', 'kategori', 'status', 'nama_kategori', 'nama_status']