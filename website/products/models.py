from django.db import models

class Kategori(models.Model):
    id_kategori = models.BigAutoField(primary_key=True)
    nama_kategori = models.TextField()
    
    def __str__(self):
        return '%s : %s' % (self.id_kategori, self.nama_kategori)
    

class Status(models.Model): 
    id_status = models.BigAutoField(primary_key=True)
    nama_status = models.TextField()
    
    def  __str__(self):
        return '%s : %s' % (self.id_status, self.nama_status)

class Product(models.Model):
    id_produk = models.BigAutoField(primary_key=True)
    nama_produk = models.TextField()
    harga = models.IntegerField()
    kategori_id = models.ForeignKey(Kategori, on_delete=models.CASCADE)
    status_id = models.ForeignKey(Status, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return '%s : %s' % (self.id_produk, self.nama_produk)