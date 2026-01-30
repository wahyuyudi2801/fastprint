from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .serializer import CategorySerializer, ProductSerializer, StatusSerializer
from .models import Kategori, Product, Status
import requests

# Product
@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        products = Product.objects.all()

        status_id = request.query_params.get('status')
        if status_id:
            products = products.filter(status_id=status_id)
            
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def product_detail(request, id):
    try:
        product = Product.objects.get(id_produk=id)
    except Product.DoesNotExist:
        return Response({"detail": "Data produk tidak ditemukan."},status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'PUT':
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
# 
@api_view(['GET', 'POST'])
def category_list(request):
    if request.method == 'GET':
        categories = Kategori.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def category_detail(request, id):
    try:
        category = Kategori.objects.get(id_kategori=id)
    except Kategori.DoesNotExist:
        return Response({"detail": "Data kategori tidak ditemukan."},status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = CategorySerializer(category)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
@api_view(['GET'])
def status_list(request):
    if request.method == 'GET':
        statuses = Status.objects.all()
        serializer = StatusSerializer(statuses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
def fastprint(request):
    if request.method == 'POST':
        try:
            username = request.POST.get('username')
            password = request.POST.get('password')
            api_url = "https://recruitment.fastprint.co.id/tes/api_tes_programmer"
            response = requests.post(api_url, data={'username': username, 'password': password})
            responseJSON = response.json()
            if responseJSON['error'] == 0: 
                for data in responseJSON['data']:
                    findStatus = Status.objects.filter(nama_status=data['status']).first()
                    print(findStatus)
                    if findStatus is None:
                        createStatus = Status.objects.create(nama_status=data['status'])
                        findStatus = createStatus

                    findCategory = Kategori.objects.filter(nama_kategori=data['kategori']).first()
                    if findCategory is None:
                        createCategory = Kategori.objects.create(nama_kategori=data['kategori'])
                        findCategory = createCategory

                    product = Product.objects.create(
                        id_produk=data['id_produk'],
                        nama_produk=data['nama_produk'],
                        harga=int(data['harga']),
                        kategori_id=findCategory,
                        status_id=findStatus
                    )
                    product.save()
                return Response({"message": "Berhasil menambahkan data dari API Fastprint"}, status=status.HTTP_200_OK)
            else:
                return Response(responseJSON, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)